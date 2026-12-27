"""Portable Agentit CLI entrypoint.

The CLI is an agent-facing mechanical surface. Semantic task understanding stays
with the active model. This module only dispatches explicit subcommands.
"""

from __future__ import annotations

import sys
from typing import Sequence

from router.stdio import force_portable_stdio


def main(argv: Sequence[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    force_portable_stdio()

    if args and args[0] == "cleanup":
        from router.cleanup import main as cleanup_main
        return cleanup_main(args[1:])

    if len(args) >= 2 and args[0] == "continuity" and args[1] in {"handoff", "resume", "inspect", "--help", "-h"}:
        from router.handoff_cli import main as handoff_main
        return handoff_main(args[1:])

    if args and args[0] == "ecc":
        from router.ecc import main as ecc_main
        return ecc_main(args[1:])

    if args and args[0] == "runtime":
        from router.runtime_cli import main as runtime_main
        return runtime_main(args[1:])

    if args and args[0] == "worker":
        from router.worker_context import main as worker_main
        return worker_main(args[1:])

    if args and args[0] == "verify":
        from router.verify_cli import main as verify_main

        return verify_main(args[1:])

    if args and args[0] == "bootstrap":
        from router.bootstrap import main as bootstrap_main

        return bootstrap_main(args[1:])

    if args and args[0] == "skills":
        from router.skills_cli import main as skills_main

        return skills_main(args[1:])

    if args and args[0] in {"enable", "activate", "disable", "status"}:
        from router.profile_jit_cli import main as profile_main

        return profile_main(args)

    from router.profiles import main as profiles_main

    return profiles_main(args)


if __name__ == "__main__":
    raise SystemExit(main())
