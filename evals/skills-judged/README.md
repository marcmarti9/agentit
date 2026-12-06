# Skills benchmark — blind-judged design and frontend work

`evals/paired` showed that Agentit adds nothing on small generic coding tasks, where it loads no skills. This benchmark asks the other question: **when a task needs taste or domain knowledge, does reading Agentit's skills produce a better result?**

There are no hidden tests for "is this a good landing page", so quality is decided by blind pairwise judging of rendered pages.

## Method

1. **Tasks** (`tasks/<id>/brief.md`): a SaaS landing page, a dispatcher dashboard, an accessible sign-up form and an event poster. Each asks for one self-contained `index.html`.
2. **Arms**, same model, same brief, isolated directories, two runs each:
   - `base` — plain coding agent, told not to use Agentit or any skill;
   - `agentit` — told to use Agentit and choose its own skills from the profile index.
3. **Render** (`render.mjs`): first-screen and full-page screenshots at 1440 px and 390 px through a headless Chromium browser.
4. **Blind pairs** (`pairs.py prepare`): every `base` run against every `agentit` run of the same task (four comparisons per task). Candidates are named A and B in random order; comments that name tooling are stripped; the key is kept outside the judges' folders.
5. **Judge** (`judge-prompt.md`): a stronger model than the generator looks at the eight screenshots, then the source, scores eight criteria from 1 to 5 and picks a winner. One judge per comparison, each seeing only its own folder.
6. **Score** (`pairs.py score`): join verdicts with the key.

```sh
node evals/skills-judged/render.mjs RUN/index.html RUN/shots
python evals/skills-judged/pairs.py prepare RUNS_DIR JUDGE_DIR --seed 2
python evals/skills-judged/pairs.py score JUDGE_DIR
```

## First run — 2026-12-06

Generator: Claude Code subagents on the `sonnet` alias. Judge: the `opus` alias. Raw pages, verdicts, key and usage are in `results/2026-12-06/`.

| Task | Agentit wins | Baseline wins | Skills the Agentit arm chose |
| --- | ---: | ---: | --- |
| dashboard-ui | 4 | 0 | `hallmark`, `frontend-ui-engineering` |
| landing-saas | 4 | 0 | `hallmark`, plus `marketing-and-growth` or `frontend-ui-engineering` |
| event-poster | 3 | 1 | `hallmark`, `typography-and-layout` |
| signup-form | 2 | 2 | `frontend-ui-engineering`, `accessibility` (one run also `reliable-coding`) |
| **All** | **13** | **3** | |

Mean scores (1–5) over all comparisons:

| Criterion | Agentit | Baseline |
| --- | ---: | ---: |
| fit to the brief | 4.94 | 4.31 |
| usability | 4.50 | 3.81 |
| distinctiveness | 3.88 | 3.44 |
| hierarchy | 4.06 | 3.81 |
| typography | 4.25 | 4.12 |
| colour | 4.12 | 4.06 |
| responsive | 3.44 | 3.44 |
| polish | 3.62 | 3.81 |

Cost per page: 139k tokens with Agentit against 81k without (×1.7), and 134 s against 65 s.

### What this shows

- **On design-led work the Agentit arm was preferred**, clearly for the dashboard and the landing page, where judges repeatedly described the baseline as a competent generic template and the Agentit page as having a point of view.
- **The gain is in fit, usability and distinctiveness**, not in finish: polish and the phone layout were no better, and both arms shipped visible defects (clipped selects at 390 px, awkward wraps).
- **Where the model already knows the craft, skills did not help.** The accessible form was a 2–2 split between near-identical pages, at 1.3× the tokens.
- **It is not free**: roughly 1.7× the tokens and twice the time.

### Limits — read before quoting this

- **Small sample.** Two pages per arm per task; the sixteen comparisons reuse the same sixteen pages, so they are not sixteen independent trials.
- **One judge per comparison, and judges vary.** After a rendering fix the eight affected comparisons were re-judged: one flipped from baseline to Agentit and one from Agentit to baseline purely on the corrected screenshots and a fresh judge. `verdicts-first-render/` keeps the superseded verdicts.
- **The judge is a model from the same family as the generator**, not a human design lead. It may share the skills' taste.
- **The baseline is not perfectly clean**: it ran on a machine whose global instructions mention Agentit and was told to ignore them.
- **The arms differ in more than skills**: the Agentit arm also read the core habits and, in several runs, rendered its own page to check it, which the baseline did not.
- One model, one day, four tasks, English briefs.

### Rendering fix made during this run

The first screenshots scrolled the page with animated scrolling. On pages using `scroll-behavior: smooth` the scroll never arrived, so scroll-revealed sections were captured empty and the first-screen shot started mid-page. `render.mjs` now jumps instantly. The eight comparisons for `event-poster` and `landing-saas` were re-rendered and re-judged; the table above uses the corrected verdicts (the first pass read 11–5).

## Next

More repetitions and a human judge on a sample; tasks outside visual design (framework-specific code, security review, SEO, documents); and per-skill ablations to learn which skills earn their tokens.
