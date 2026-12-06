#!/usr/bin/env python3
"""Blind pairwise judging helper for the skills benchmark.

    python evals/skills-judged/pairs.py prepare RUNS_DIR OUT_DIR --seed 7
    python evals/skills-judged/pairs.py score OUT_DIR

RUNS_DIR holds ``<arm>-<rep>/<task>/index.html`` plus a ``shots/`` folder made
by ``render.mjs``. ``prepare`` builds one folder per comparison with the two
candidates named A and B in random order and writes the answer key outside
those folders. ``score`` joins each ``verdict.json`` with the key.
"""

from __future__ import annotations

import argparse
import json
import random
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path

SHOTS = ("desktop-fold.png", "desktop-full.png", "mobile-fold.png", "mobile-full.png")
CRITERIA = ("fit", "hierarchy", "typography", "colour", "distinctiveness", "polish", "responsive", "usability")


def _runs(runs: Path) -> dict[str, dict[str, list[Path]]]:
    found: dict[str, dict[str, list[Path]]] = defaultdict(lambda: defaultdict(list))
    for page in sorted(runs.glob("*/*/index.html")):
        arm = page.parent.parent.name.rsplit("-", 1)[0]
        found[page.parent.name][arm].append(page.parent)
    return found


def prepare(runs: Path, out: Path, seed: int) -> None:
    rng = random.Random(seed)
    key = {}
    for task, arms in sorted(_runs(runs).items()):
        if len(arms) != 2:
            raise SystemExit(f"{task}: expected two arms, found {sorted(arms)}")
        (first, first_runs), (second, second_runs) = sorted(arms.items())
        number = 0
        for left in first_runs:
            for right in second_runs:
                number += 1
                pair = out / f"{task}-{number}"
                pair.mkdir(parents=True, exist_ok=False)
                sides = [(first, left), (second, right)]
                rng.shuffle(sides)
                for letter, (_, source) in zip("AB", sides):
                    text = (source / "index.html").read_text(encoding="utf-8")
                    # Comments can name the tooling that produced the page.
                    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
                    text = re.sub(r"/\*(?:(?!\*/).)*?(?:hallmark|agentit|skill)(?:(?!\*/).)*?\*/", "", text, flags=re.S | re.I)
                    (pair / f"{letter}.html").write_text(text, encoding="utf-8", newline="\n")
                    for shot in SHOTS:
                        shutil.copyfile(source / "shots" / shot, pair / f"{letter}-{shot}")
                shutil.copyfile(Path(__file__).resolve().parent / "tasks" / task / "brief.md", pair / "BRIEF.md")
                key[pair.name] = {"task": task, **{letter: f"{arm}:{source.parent.name}" for letter, (arm, source) in zip("AB", sides)},
                                  **{f"{letter}_arm": arm for letter, (arm, _) in zip("AB", sides)}}
    out.mkdir(parents=True, exist_ok=True)
    (out.parent / f"{out.name}-key.json").write_text(json.dumps(key, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(key)} comparisons prepared in {out}; key written next to it")


def score(out: Path) -> None:
    key = json.loads((out.parent / f"{out.name}-key.json").read_text(encoding="utf-8"))
    wins: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    totals: dict[str, dict[str, list[float]]] = defaultdict(lambda: defaultdict(list))
    rows = []
    for name, entry in sorted(key.items()):
        verdict_path = out / name / "verdict.json"
        if not verdict_path.is_file():
            rows.append(f"| {name} | — | missing verdict |")
            continue
        verdict = json.loads(verdict_path.read_text(encoding="utf-8"))
        winner = verdict["winner"]
        arm = entry[f"{winner}_arm"] if winner in ("A", "B") else "tie"
        wins[entry["task"]][arm] += 1
        wins["ALL"][arm] += 1
        for letter in "AB":
            for criterion in CRITERIA:
                value = verdict["scores"][letter].get(criterion)
                if isinstance(value, (int, float)):
                    totals[entry[f"{letter}_arm"]][criterion].append(value)
        rows.append(f"| {name} | {arm} | {verdict.get('confidence', '')} | {verdict.get('reason', '')[:140]} |")
    arms = sorted(arm for arm in totals)
    print("| Task | " + " | ".join(f"{arm} wins" for arm in arms) + " | ties |")
    print("| --- |" + " ---: |" * (len(arms) + 1))
    for task in sorted(wins, key=lambda t: (t == "ALL", t)):
        print(f"| {task} | " + " | ".join(str(wins[task][arm]) for arm in arms) + f" | {wins[task]['tie']} |")
    print("\n| Criterion (1-5) | " + " | ".join(arms) + " |")
    print("| --- |" + " ---: |" * len(arms))
    for criterion in CRITERIA:
        cells = []
        for arm in arms:
            values = totals[arm][criterion]
            cells.append(f"{sum(values) / len(values):.2f}" if values else "—")
        print(f"| {criterion} | " + " | ".join(cells) + " |")
    print("\n| Comparison | Winner | Confidence | Reason |\n| --- | --- | --- | --- |")
    print("\n".join(rows))


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", newline="\n")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    prep = sub.add_parser("prepare")
    prep.add_argument("runs", type=Path)
    prep.add_argument("out", type=Path)
    prep.add_argument("--seed", type=int, default=7)
    scorer = sub.add_parser("score")
    scorer.add_argument("out", type=Path)
    args = parser.parse_args()
    if args.command == "prepare":
        prepare(args.runs, args.out, args.seed)
    else:
        score(args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
