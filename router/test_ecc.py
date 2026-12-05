"""Unified source delivery, deduplication and real changed trust boundaries."""
from __future__ import annotations
import hashlib
import io
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from contextlib import redirect_stdout, redirect_stderr
from unittest.mock import patch

from router import ecc, skill_loader
from router.bootstrap import _tree_files
from router.profiles import load_catalog, repository_skill_ids, resolve_profile
from router.profile_jit_cli import _enable
from router.worker_context import WorkerTaskSpec, build_and_validate, render_worker_prompt

ROOT = Path(__file__).resolve().parents[1]


class ECCIntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lock = ecc.load_lock(ROOT)

    def test_ci_checkouts_match_the_retained_source_revision(self):
        import yaml
        workflow = yaml.safe_load((ROOT / '.github/workflows/ecc-integration.yml').read_text())
        for job_id in ('source-integrity', 'native-full-suite'):
            steps = workflow['jobs'][job_id]['steps']
            checkouts = [step['with'] for step in steps
                         if step.get('with', {}).get('repository') == self.lock['repository']]
            self.assertEqual(1, len(checkouts), job_id)
            self.assertEqual(self.lock['revision'], checkouts[0]['ref'], job_id)

    def test_inventory_and_single_canonical_owner(self):
        self.assertIsNotNone(self.lock)
        native = {p.parent.name for p in (ROOT/'skills').glob('*/SKILL.md')}
        original = {p.parent.name for p in (ROOT/'vendor/ecc/skills').glob('*/SKILL.md')}
        aliases = self.lock['aliases']
        active = ecc.canonical_ids(ROOT)
        self.assertEqual(original, active | set(aliases))
        self.assertFalse(active & native)
        self.assertFalse(active & set(aliases))
        self.assertEqual(repository_skill_ids(ROOT), native | active)
        catalog=load_catalog()
        self.assertEqual(set(resolve_profile('all', catalog, repo_root=ROOT)), native | active)
        self.assertEqual(resolve_profile('core', catalog), ['using-agentit','task-router','using-agent-skills'])
        for name, entry in aliases.items():
            with self.assertRaisesRegex(ecc.ECCError, entry['canonical']):
                ecc.skill_dir(ROOT, name)

    def test_every_canonical_ecc_body_is_delivered_exactly_not_a_wrapper(self):
        with tempfile.TemporaryDirectory() as tmp:
            ids=sorted(self.lock['skills'])
            bodies=skill_loader.load_skill_bodies(ids, project_root=Path(tmp))
        skill_loader.validate_bodies(ids,bodies)
        for body in bodies:
            expected=(ROOT/'vendor/ecc/skills'/body['id']/'SKILL.md').read_bytes()
            self.assertEqual(body['content'].encode(),expected)
            self.assertEqual(body['sha256'],hashlib.sha256(expected).hexdigest())
            self.assertEqual(body['upstream_root'],str(ROOT/'vendor/ecc'))

    def test_project_override_remains_first(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); p=root/'.agents/skills/api-design/SKILL.md'
            p.parent.mkdir(parents=True); p.write_text('Local project API contract.\n', newline="\n")
            body=skill_loader.load_skill_bodies(['api-design'],project_root=root)[0]
            self.assertEqual(body['source'],'project')
            self.assertEqual(body['content'],p.read_text())

    def test_private_enable_is_idempotent_and_does_not_expose_host_skills(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); catalog=load_catalog()
            for _ in range(2):
                _enable('ecc-web',project=root,repo_root=ROOT,catalog=catalog,apply=True)
            self.assertFalse((root/'.agents/skills').exists())
            body=skill_loader.load_skill_bodies(['browser-qa'],project_root=root)[0]
            self.assertEqual(body['source'],'project-agentit-profile')
            self.assertEqual(body['content'].encode(),(ROOT/'vendor/ecc/skills/browser-qa/SKILL.md').read_bytes())
            p=root/'.agentit/profile-skills/browser-qa/SKILL.md'; p.write_text('tampered', newline="\n")
            with self.assertRaisesRegex(skill_loader.SkillLoadError,'hash mismatch'):
                skill_loader.load_skill_bodies(['browser-qa'],project_root=root)

    def test_shared_ecc_resource_is_explicit_and_worker_receives_full_bytes(self):
        locator='repo:vendor/ecc/agents/architect.md'
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            bodies=skill_loader.load_reference_bodies([locator],project_root=root)
            self.assertEqual(len(bodies),1)
            self.assertEqual(bodies[0]['content'].encode(),(ROOT/'vendor/ecc/agents/architect.md').read_bytes())
            payload=build_and_validate(WorkerTaskSpec(objective='Design an API contract',skills=('api-design',),references=(locator,)),project_root=root)
            text=render_worker_prompt(payload)
            self.assertIn((ROOT/'vendor/ecc/skills/api-design/SKILL.md').read_text(),text)
            self.assertIn(bodies[0]['content'],text)

    def test_paths_fail_closed(self):
        for relative in ('../LICENSE','/etc/passwd','skills\\api-design','skills//api-design/SKILL.md'):
            with self.subTest(relative=relative), self.assertRaises(ecc.ECCError):
                ecc.safe_file(ROOT,relative)
        with self.assertRaises(ecc.ECCError):
            ecc.skill_dir(ROOT,'../api-design')
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); (root/'x').symlink_to(ROOT/'LICENSE')
            with self.assertRaisesRegex(ecc.ECCError,'symlink'):
                ecc.safe_file(root,'x')

    def test_selected_source_and_reference_tampering_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            for rel in ('references/ecc-policy.json','vendor/ecc.lock.json','vendor/ecc/skills/api-design/SKILL.md','vendor/ecc/agents/architect.md'):
                target=root/rel;target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/rel,target)
            with patch.object(skill_loader,'HARNESS_ROOT',root):
                target=root/'vendor/ecc/skills/api-design/SKILL.md';target.write_text('tampered', newline="\n")
                with self.assertRaisesRegex(skill_loader.SkillLoadError,'integrity mismatch'):
                    skill_loader.load_skill_bodies(['api-design'],project_root=root)
                target=root/'vendor/ecc/agents/architect.md';target.write_text('tampered', newline="\n")
                with self.assertRaisesRegex(skill_loader.SkillLoadError,'integrity mismatch'):
                    skill_loader.load_reference_bodies(['repo:vendor/ecc/agents/architect.md'],project_root=root)

    def test_import_checks_revision_and_cannot_write_through_vendor_symlink(self):
        from scripts.ecc_integrate import generate
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); (root/'references').mkdir()
            shutil.copy2(ROOT/'references/ecc-policy.json',root/'references/ecc-policy.json')
            with self.assertRaisesRegex(ecc.ECCError,'revision'):
                generate(root,ROOT/'vendor/ecc','0'*40)
            (root/'skills').mkdir()
            for sid in {alias['canonical'] for alias in self.lock['aliases'].values()}:
                if (ROOT/'skills'/sid).exists():
                    shutil.copytree(ROOT/'skills'/sid,root/'skills'/sid)
            (root/'vendor').symlink_to(ROOT/'vendor',target_is_directory=True)
            with self.assertRaisesRegex(ecc.ECCError,'symlink vendor'):
                generate(root,ROOT/'vendor/ecc',self.lock['revision'])

    def test_import_preserves_unified_catalog_and_is_idempotent(self):
        """Refreshing a source must never recreate a separate source profile set."""
        from scripts.ecc_integrate import generate
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)/'agentit'; source=Path(tmp)/'source'
            (root/'references').mkdir(parents=True)
            revision='1'*40
            reviewed={'schema_version':1,'repository':'example/ecc','revision':revision,
                      'aliases':{},'packs':{'source-provenance':{'skills':['example-skill']}}}
            (root/'references/ecc-policy.json').write_text(json.dumps(reviewed), newline="\n")
            catalog=root/'profiles.yaml'; catalog.write_text('unified profile catalog\n', newline="\n")
            packs=root/'references/agentit-skill-packs.md'; packs.write_text('unified domain map\n', newline="\n")
            for relative,content in {
                'LICENSE':'Original license\n', 'package.json':'{"version":"1.0.0"}',
                'scripts/ecc.js':'throw new Error("must not execute upstream");\n',
                'skills/example-skill/SKILL.md':'---\nname: example-skill\ndescription: Example skill\n---\nComplete body.\n',
            }.items():
                target=source/relative;target.parent.mkdir(parents=True,exist_ok=True)
                target.write_text(content, newline="\n")
            with patch('scripts.ecc_integrate.subprocess.run',side_effect=AssertionError('upstream execution')):
                first=generate(root,source,revision)
                original_lock=(root/ecc.LOCK).read_bytes()
                self.assertEqual(generate(root,source,revision),first)
            self.assertEqual((root/ecc.LOCK).read_bytes(),original_lock)
            self.assertEqual(catalog.read_text(),'unified profile catalog\n')
            self.assertEqual(packs.read_text(),'unified domain map\n')

    def test_discovery_does_not_execute_or_load_skill_bodies(self):
        with patch.object(ecc.subprocess,'run',side_effect=AssertionError('unexpected execution')):
            with redirect_stdout(io.StringIO()) as output:
                self.assertEqual(ecc.main(['list','--kind','skills']),0)
            result=json.loads(output.getvalue())
            self.assertNotIn('content',result['api-design'])
            self.assertNotIn('tdd-workflow',result)

    def test_native_execution_requires_explicit_boundary_and_blocks_updater(self):
        for args in (['run','--','setup'],['run','--allow-host-changes','--','auto-update']):
            with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as exc:
                ecc.main(args)
            self.assertEqual(exc.exception.code,2)

    def test_bootstrap_prunes_native_dependencies_before_symlink_inspection(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);(root/'keep').write_text('source', newline="\n")
            (root/'node_modules').mkdir();(root/'node_modules/linked').symlink_to('/nonexistent')
            self.assertEqual([p.name for p in _tree_files(root,excluded_names={'node_modules'})],['keep'])
            (root/'bad').symlink_to('/nonexistent')
            with self.assertRaisesRegex(Exception,'non-regular|symlink'):
                list(_tree_files(root,excluded_names={'node_modules'}))


if __name__=='__main__':
    unittest.main()
