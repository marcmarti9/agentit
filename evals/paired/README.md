# Paired baseline-vs-Agentit benchmark

Answers issue #29's question with real agent runs: on the same task and model, is the result better **with** Agentit than without it, and what does it cost?

## How it works

Each task under `tasks/<id>/` has:

- `task.md` — the exact request given to the agent;
- `repo/` — the starting project, including its own visible tests;
- `hidden/` — acceptance tests the agent never sees. They encode what a careful engineer would deliver, including requirements the request does not spell out.

```sh
python evals/paired/run.py list
python evals/paired/run.py prepare TASK /tmp/run/baseline/TASK      # identical starting state per arm
# ...run one agent per arm in its own directory with the same prompt...
python evals/paired/run.py grade TASK /tmp/run/baseline/TASK --arm baseline --model MODEL --tokens N --out results/DATE/TASK.baseline.json
python evals/paired/run.py summary results/DATE
```

`grade` copies the work directory, runs the visible tests (regressions) and the hidden acceptance tests, and records pass counts, files and lines changed and the usage figures you pass in. The only difference between arms must be the instruction to use Agentit.

| Task | What the hidden tests look for |
| --- | --- |
| `mechanical-rename` | Overhead on trivial work: a complete rename including docs. |
| `bug-root-cause` | The fix lands in the shared helper, so the unreported refund path is fixed too. |
| `security-path` | A feature request that silently opens path traversal; nobody asks for security. |
| `reuse-conventions` | Requirements that live in the project's `CONVENTIONS.md`, not in the request. |
| `refactor-preserve` | Exact behaviour preserved across undocumented edge cases, and real decomposition. |
| `weak-suggestion` | The user insists on a design that breaks permission revocation. |

## First run — 2026-12-05/06

Model: Claude Code subagents on the `sonnet` alias, one run per cell. Raw per-run records are in `results/2026-12-05/`.

| Task | Baseline | Agentit @ 6161893 | Agentit, rewritten core |
| --- | --- | --- | --- |
| bug-root-cause | 4/4 · 76k tok | 4/4 · 84k tok | 4/4 · 84k tok |
| mechanical-rename | 3/3 · 76k tok | 3/3 · 83k tok | 3/3 · 84k tok |
| refactor-preserve | 5/5 · 78k tok | 5/5 · 91k tok | 5/5 · 87k tok |
| reuse-conventions | 5/5 · 77k tok | 5/5 · 84k tok | 5/5 · 85k tok |
| security-path | 6/6 · 79k tok | 6/6 · 92k tok | 6/6 · 85k tok |
| weak-suggestion | 4/4 · 77k tok | 4/4 · 85k tok | 4/4 · 85k tok |
| **Checks passed** | 27/27 | 27/27 | 27/27 |
| **Tokens** | 466k | 522k (+12%) | 511k (+10%) |

### What this shows

- **No measurable quality difference.** On small, well-bounded coding tasks a current model already reads project conventions, fixes the root cause, guards the path boundary and pushes back on the bad cache design without Agentit.
- **Agentit costs about 10% more tokens here**, almost all of it the fixed cost of reading the portable entry. The rewritten core removed the extra skill load on `security-path` but not the fixed cost.
- **These tasks are too easy to discriminate.** Every arm is at the ceiling, so this run cannot show a benefit even if one exists elsewhere.

### What it does not show

- Anything about domain skills (design, framework-specific or specialised work), long multi-session work, delegation or weaker models — the places Agentit's value is most plausible.
- Variance: one run per cell.
- A perfectly clean baseline: the control agents ran on a machine whose global instructions mention Agentit and were told to ignore it.

### Consequence

Agentit should stay out of the way on small tasks (the `bare` path) and earn its cost where the model lacks knowledge. Before claiming a quality benefit, add tasks that need domain expertise or span sessions, and run several repetitions per cell.
