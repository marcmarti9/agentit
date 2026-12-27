#!/usr/bin/env python3
"""Run Agentit's unittest suites the same way on Linux, macOS and Windows.

    python scripts/run_tests.py            # router/ and tests/
    python scripts/run_tests.py router     # one suite
    python scripts/run_tests.py router.test_skills_cli tests/test_chat_entry.py

Two platform differences are handled here instead of in every test:

* Text defaults. The tests read and write UTF-8 fixtures; the interpreter is
  re-executed in UTF-8 mode when the platform default is a legacy code page.
* Symbolic links. Many tests create a symlink to prove it is rejected. Windows
  only allows that with Developer Mode or an elevated shell; without the
  privilege those tests are reported as skipped instead of failing.
"""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SUITES = ("router", "tests")


def _can_symlink() -> bool:
    with tempfile.TemporaryDirectory() as scratch:
        try:
            os.symlink(os.path.join(scratch, "target"), os.path.join(scratch, "link"))
        except (OSError, NotImplementedError):
            return False
    return True


def _skip_symlink_tests_without_privilege() -> None:
    if _can_symlink():
        return
    real_symlink = os.symlink

    def symlink(*args, **kwargs):
        try:
            return real_symlink(*args, **kwargs)
        except OSError as error:
            raise unittest.SkipTest(f"symbolic links are not permitted here: {error}") from error

    os.symlink = symlink


def _use_canonical_temp_dir() -> None:
    """Give fixtures one spelling of the temporary directory.

    Windows may hand out TEMP as an 8.3 short path (``RUNNER~1``) while resolved
    paths use the long name (``runneradmin``). Containment checks under test
    compare the two, so fixtures created under the short spelling look like they
    escape their own root.
    """
    canonical = os.path.realpath(tempfile.gettempdir())
    tempfile.tempdir = canonical
    for name in ("TMPDIR", "TEMP", "TMP"):
        if name in os.environ:
            os.environ[name] = canonical


def _load(loader: unittest.TestLoader, target: str) -> unittest.TestSuite:
    path = ROOT / target
    if path.is_dir():
        return loader.discover(str(path), pattern="test_*.py", top_level_dir=str(ROOT) if target == "router" else None)
    if path.is_file():
        return loader.discover(str(path.parent), pattern=path.name, top_level_dir=str(ROOT) if path.parent.name == "router" else None)
    return loader.loadTestsFromName(target)


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if not sys.flags.utf8_mode:
        return subprocess.call([sys.executable, "-X", "utf8", str(Path(__file__).resolve()), *args], cwd=ROOT)
    os.chdir(ROOT)
    sys.path.insert(0, str(ROOT))
    _use_canonical_temp_dir()
    _skip_symlink_tests_without_privilege()
    loader = unittest.TestLoader()
    suite = unittest.TestSuite(_load(loader, target) for target in (args or SUITES))
    result = unittest.TextTestRunner(verbosity=1).run(suite)
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main())
