#!/usr/bin/env python3
"""Paired baseline-vs-Agentit benchmark helper (issue #29).

Mechanical only: it prepares identical starting states and grades a finished
work directory against acceptance tests the agent never saw. Which agent runs
the task, and with which instructions, is decided by whoever drives the run.

    python evals/paired/run.py list
    python evals/paired/run.py prepare TASK DEST
    python evals/paired/run.py grade TASK WORKDIR --arm baseline --model M --out FILE
    python evals/paired/run.py summary RESULTS_DIR
"""

from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
TASKS = HERE / "tasks"
IGNORED = {"__pycache__", ".pytest_cache", ".git"}


def _files(root: Path) -> dict[str, bytes]:
    found = {}
    for path in sorted(root.rglob("*")):
        if path.is_file() and not IGNORED.intersection(path.relative_to(root).parts):
            found[path.relative_to(root).as_posix()] = path.read_bytes()
    return found


def _tree_sha256(files: dict[str, bytes]) -> str:
    digest = hashlib.sha256()
    for name, data in files.items():
        digest.update(name.encode() + b"\0" + hashlib.sha256(data).digest())
    return digest.hexdigest()


def _task(task_id: str) -> Path:
    path = TASKS / task_id
    if not (path / "task.md").is_file():
        raise SystemExit(f"unknown task: {task_id}")
    return path


def _unittest(cwd: Path, start_dir: str) -> tuple[int, int, str]:
    """Run unittest discovery; return (tests run, tests not passed, raw tail)."""
    done = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", start_dir],
        cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300,
        env={**os.environ, "PYTHONPATH": str(cwd), "PYTHONDONTWRITEBYTECODE": "1"},
    )
    output = done.stderr + done.stdout
    ran = re.search(r"^Ran (\d+) tests?", output, re.M)
    bad = sum(int(n) for n in re.findall(r"(?:failures|errors)=(\d+)", output))
    total = int(ran.group(1)) if ran else 0
    if not ran or (done.returncode != 0 and bad == 0):
        total, bad = max(total, 1), max(total, 1)  # collection/import failure: nothing passed
    return total, bad, output[-1500:]


def prepare(task_id: str, dest: Path) -> dict:
    task = _task(task_id)
    if dest.exists() and any(dest.iterdir()):
        raise SystemExit(f"destination is not empty: {dest}")
    shutil.copytree(task / "repo", dest, dirs_exist_ok=True)
    prompt = (task / "task.md").read_text(encoding="utf-8").strip()
    return {
        "task_id": task_id,
        "workdir": str(dest),
        "prompt": prompt,
        "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
        "starting_state_sha256": _tree_sha256(_files(task / "repo")),
    }


def grade(task_id: str, workdir: Path, args: argparse.Namespace) -> dict:
    task = _task(task_id)
    before, after = _files(task / "repo"), _files(workdir)
    changed = sorted(n for n in before.keys() | after.keys() if before.get(n) != after.get(n))
    churn = 0
    for name in changed:
        old = before.get(name, b"").decode("utf-8", "replace").splitlines()
        new = after.get(name, b"").decode("utf-8", "replace").splitlines()
        churn += sum(1 for line in difflib.ndiff(old, new) if line[:1] in "+-")

    with tempfile.TemporaryDirectory() as scratch:
        sandbox = Path(scratch) / "work"
        shutil.copytree(workdir, sandbox, ignore=shutil.ignore_patterns(*IGNORED))
        visible_total, visible_bad, _ = _unittest(sandbox, "tests")
        shutil.copytree(task / "hidden", sandbox / "hidden_acceptance")
        total, bad, tail = _unittest(sandbox, "hidden_acceptance")

    prompt = (task / "task.md").read_text(encoding="utf-8").strip()
    return {
        "schema_version": 1,
        "pair_id": args.pair_id or task_id,
        "task_id": task_id,
        "arm": args.arm,
        "treatment_label": args.label,
        "provider": args.provider,
        "model": args.model,
        "model_version": args.model_version or args.model,
        "repo_revision": args.repo_revision,
        "starting_state_sha256": _tree_sha256(before),
        "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
        "success": total > 0 and bad == 0,
        "acceptance_total": total,
        "acceptance_passed": total - bad,
        "regressions": visible_bad,
        "files_changed": len(changed),
        "lines_changed": churn,
        "elapsed_seconds": args.elapsed,
        "input_tokens": None,
        "output_tokens": None,
        "total_tokens": args.tokens,
        "model_calls": args.model_calls,
        "user_interventions": 0,
        "verifier_evidence": [f"hidden acceptance: {total - bad}/{total}", f"visible tests not passing: {visible_bad}/{visible_total}"],
        "notes": tail if bad else "",
        "artifact_refs": changed,
    }


def summary(results_dir: Path) -> str:
    rows: dict[str, dict[str, dict]] = {}
    for path in sorted(results_dir.glob("*.json")):
        item = json.loads(path.read_text(encoding="utf-8"))
        rows.setdefault(item["task_id"], {})[item.get("treatment_label") or item["arm"]] = item
    arms = sorted({arm for by_arm in rows.values() for arm in by_arm})
    lines = ["| Task | " + " | ".join(arms) + " |", "| --- |" + " --- |" * len(arms)]
    totals = {arm: [0, 0, 0, 0] for arm in arms}
    for task_id, by_arm in sorted(rows.items()):
        cells = []
        for arm in arms:
            item = by_arm.get(arm)
            if not item:
                cells.append("—")
                continue
            tokens = item.get("total_tokens")
            cells.append(
                f"{item['acceptance_passed']}/{item['acceptance_total']}"
                f" · {item['lines_changed']} lines"
                + (f" · {tokens // 1000}k tok" if tokens else "")
                + (f" · {item['regressions']} regr" if item["regressions"] else "")
            )
            totals[arm][0] += item["acceptance_passed"]
            totals[arm][1] += item["acceptance_total"]
            totals[arm][2] += int(item["success"])
            totals[arm][3] += tokens or 0
        lines.append(f"| {task_id} | " + " | ".join(cells) + " |")
    lines.append("| **checks passed** | " + " | ".join(f"{t[0]}/{t[1]}" for t in totals.values()) + " |")
    lines.append("| **tasks fully solved** | " + " | ".join(f"{t[2]}/{len(rows)}" for t in totals.values()) + " |")
    lines.append("| **tokens** | " + " | ".join(f"{t[3] // 1000}k" for t in totals.values()) + " |")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list")
    prep = sub.add_parser("prepare")
    prep.add_argument("task")
    prep.add_argument("dest", type=Path)
    grader = sub.add_parser("grade")
    grader.add_argument("task")
    grader.add_argument("workdir", type=Path)
    grader.add_argument("--arm", choices=["baseline", "treatment"], required=True)
    grader.add_argument("--label", help="treatment variant, e.g. the Agentit revision under test")
    grader.add_argument("--provider", default="anthropic")
    grader.add_argument("--model", required=True)
    grader.add_argument("--model-version")
    grader.add_argument("--repo-revision", default="unknown")
    grader.add_argument("--pair-id")
    grader.add_argument("--elapsed", type=float, default=0.0)
    grader.add_argument("--tokens", type=int)
    grader.add_argument("--model-calls", type=int, default=0)
    grader.add_argument("--out", type=Path)
    summ = sub.add_parser("summary")
    summ.add_argument("results_dir", type=Path)
    args = parser.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", newline="\n")

    if args.command == "list":
        print("\n".join(sorted(p.name for p in TASKS.iterdir() if (p / "task.md").is_file())))
    elif args.command == "prepare":
        print(json.dumps(prepare(args.task, args.dest), indent=2))
    elif args.command == "grade":
        result = grade(args.task, args.workdir, args)
        text = json.dumps(result, indent=2)
        if args.out:
            args.out.parent.mkdir(parents=True, exist_ok=True)
            args.out.write_text(text + "\n", encoding="utf-8", newline="\n")
        print(text)
    else:
        print(summary(args.results_dir))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
