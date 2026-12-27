"""The Round Table owns every multi-expert decision: contracts and retired owners."""

import hashlib
import json
import re
import unittest
from pathlib import Path

from router.ecc import ECCError, skill_dir
from router.profiles import load_catalog, resolve_profile


REPOSITORY = Path(__file__).resolve().parents[1]
TABLE = REPOSITORY / "skills" / "round-table"
RETIRED_NATIVE = ("adversarial-idea-review", "executive-orchestration")
RETIRED_ECC = ("council", "council-multi-model", "dev-team", "team-builder")


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class RoundTableTests(unittest.TestCase):
    def test_available_for_business_and_engineering_but_not_core(self) -> None:
        catalog = load_catalog(REPOSITORY / "profiles.yaml")
        self.assertNotIn("round-table", resolve_profile("core", catalog, repo_root=REPOSITORY))
        for profile in ("product", "executive", "research", "growth", "social", "engineering",
                        "backend", "design", "agent-systems", "all"):
            with self.subTest(profile=profile):
                self.assertIn("round-table", resolve_profile(profile, catalog, repo_root=REPOSITORY))

    def test_retired_skills_have_one_owner(self) -> None:
        resolved = resolve_profile("all", load_catalog(REPOSITORY / "profiles.yaml"), repo_root=REPOSITORY)
        for skill in RETIRED_NATIVE:
            self.assertFalse((REPOSITORY / "skills" / skill).exists(), skill)
            self.assertNotIn(skill, resolved)
        for skill in RETIRED_ECC:
            self.assertNotIn(skill, resolved)
            with self.assertRaisesRegex(ECCError, "select round-table instead"):
                skill_dir(REPOSITORY, skill)

    def test_router_selects_the_table_and_keeps_routine_work_out(self) -> None:
        router = read(REPOSITORY / "skills/task-router/SKILL.md")
        self.assertIn("Select `round-table` for consequential or materially uncertain decisions", router)
        self.assertIn("mesa redonda", router)
        self.assertIn("A routine fix needs no table", router)
        self.assertNotIn("round-table", read(REPOSITORY / "skills/using-agent-skills/SKILL.md"))

    def test_every_seat_reads_a_skill_that_exists(self) -> None:
        rows = [line for line in read(TABLE / "references/seats.md").splitlines()
                if line.startswith("| ") and "`" in line]
        self.assertGreater(len(rows), 20)
        for row in rows:
            for skill in re.findall(r"`([a-z0-9-]+)`", row):
                with self.subTest(skill=skill):
                    self.assertTrue((skill_dir(REPOSITORY, skill) / "SKILL.md").is_file())

    def test_method_contracts(self) -> None:
        body = read(TABLE / "SKILL.md")
        for marker in ("mesa redonda", "Never your view", "whoever lives with the result", "contrarian",
                       "do not count votes", "Best objection", "A recommendation is not permission",
                       "one-context table", "The customer seat is not a customer", "outside voice: absent"):
            self.assertIn(marker, body)
        for target in re.findall(r"\]\((references/[^)]+)\)", body):
            self.assertTrue((TABLE / target).is_file(), target)
        self.assertTrue((REPOSITORY / "vendor/ecc/skills/council-multi-model/SKILL.md").is_file())

    def test_contrarian_keeps_evidence_and_kill_gates(self) -> None:
        body = read(TABLE / "references/contrarian.md")
        for marker in ("FACT", "SIGNAL", "ANECDOTE", "HYPOTHESIS", "ASSUMPTION", "KILL GATES",
                       "PROCEED_WITH_GATES", "Minimum Viable Replacement", "services trap"):
            self.assertIn(marker, body)

    def test_canonical_upstream_sources_stay_untouched(self) -> None:
        self.assertFalse((REPOSITORY / "scripts/apply-agentit-skill-overlays.py").exists())
        lock = json.loads(read(REPOSITORY / "skills/UPSTREAM_LOCK.json"))
        item = next(m for m in lock["mappings"] if m["skill"] == "idea-refine")
        body = (REPOSITORY / "skills/idea-refine/SKILL.md").read_bytes()
        self.assertEqual(hashlib.sha256(body).hexdigest(), item["files"]["SKILL.md"]["sha256"])
        destinations = [m.get("destination", "skills/" + m["skill"]) for m in lock["mappings"]]
        self.assertNotIn("skills/using-agent-skills", destinations)
        self.assertIn("vendor/agent-skills/using-agent-skills", destinations)


if __name__ == "__main__":
    unittest.main()
