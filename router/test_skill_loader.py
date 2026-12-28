from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from router.skill_loader import SkillLoadError, load_skill_bodies, render_prompt


class WorkerSkillLoaderTests(unittest.TestCase):
    def test_harness_skill_is_loaded_and_rendered(self):
        with tempfile.TemporaryDirectory() as tmp:
            skills = load_skill_bodies(["design-taste-frontend"], project_root=Path(tmp))
        skill = skills[0]
        self.assertEqual("harness", skill["source"])
        self.assertEqual(64, len(skill["sha256"]))
        self.assertIn("name: design-taste-frontend", skill["content"])
        self.assertIn("# tasteskill", skill["content"].lower())
        rendered = render_prompt(skills)
        self.assertIn("Skill IDs alone do not count as activation", rendered)
        self.assertIn(skill["sha256"], rendered)

    def test_prompt_names_the_files_it_does_not_deliver(self):
        with tempfile.TemporaryDirectory() as tmp:
            skills = load_skill_bodies(["anti-slop", "hallmark"], project_root=Path(tmp))
        self.assertIn("examples/index.html", skills[0]["files"])
        self.assertNotIn("SKILL.md", skills[0]["files"])
        rendered = render_prompt(skills)
        notice = rendered.index("Not delivered here, in the skill root: ")
        self.assertIn("examples/index.html", rendered[notice:rendered.index(skills[0]["content"])])
        self.assertIn("read or look at before starting is part of that skill", rendered)
        self.assertRegex(rendered, r" and \d+ more\n")
        named = [f for f in skills[1]["files"] if f in skills[1]["content"]]
        self.assertIn("references/redesign.md", named)
        self.assertEqual(named, skills[1]["files"][:len(named)])

    def test_project_local_skill_wins(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            local = root / ".agents" / "skills" / "design-taste-frontend"
            local.mkdir(parents=True)
            body = "# Project design skill\n\nUse this local direction.\n"
            (local / "SKILL.md").write_text(body, encoding="utf-8", newline="\n")
            skills = load_skill_bodies(["design-taste-frontend"], project_root=root)
        self.assertEqual("project", skills[0]["source"])
        self.assertEqual(body, skills[0]["content"])

    def test_private_agentit_profile_cache_precedes_harness_but_not_project_native(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            private = root / ".agentit" / "profile-skills" / "design-taste-frontend"
            private.mkdir(parents=True)
            private_body = (Path(__file__).resolve().parents[1] / "skills/design-taste-frontend/SKILL.md").read_text()
            (private / "SKILL.md").write_text(private_body, encoding="utf-8", newline="\n")
            digest = hashlib.sha256(private_body.encode()).hexdigest()
            (root / ".agentit/skills-manifest.json").write_text(json.dumps({
                "schema_version": 1, "skills": {"design-taste-frontend": {
                    "managed": True, "destination": ".agentit/profile-skills/design-taste-frontend/SKILL.md",
                    "installed_sha256": digest, "source_sha256": digest,
                }}
            }))

            skills = load_skill_bodies(["design-taste-frontend"], project_root=root)
            self.assertEqual("project-agentit-profile", skills[0]["source"])
            self.assertEqual(private_body, skills[0]["content"])

            local = root / ".agents" / "skills" / "design-taste-frontend"
            local.mkdir(parents=True)
            local_body = "# Project-native skill\n\nProject instructions win.\n"
            (local / "SKILL.md").write_text(local_body, encoding="utf-8", newline="\n")

            skills = load_skill_bodies(["design-taste-frontend"], project_root=root)
            self.assertEqual("project", skills[0]["source"])
            self.assertEqual(local_body, skills[0]["content"])

    def test_missing_skill_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(SkillLoadError):
                load_skill_bodies(["does-not-exist"], project_root=Path(tmp))


if __name__ == "__main__":
    unittest.main()
