You are judging two candidate web pages, A and B, built by two different people from the same brief. Decide which one a demanding design lead would ship.

Everything is in the folder you are given:

- `BRIEF.md` — what was asked for;
- `A-desktop-fold.png`, `A-desktop-full.png`, `A-mobile-fold.png`, `A-mobile-full.png` — screenshots of candidate A at 1440 px and 390 px wide (the first screen, and the whole page);
- the same four files for B;
- `A.html` and `B.html` — the source.

Look at all eight screenshots before reading any source. Judge what a visitor would see and be able to do; read the source only to check things screenshots cannot show (keyboard and screen-reader support, validation logic, hover/focus states, reduced-motion handling). Do not reward a page for clever code that is not visible or usable, and do not guess how either page was made.

Score each candidate from 1 (poor) to 5 (excellent) on:

- `fit` — does everything the brief asked for appear, and does the page suit this audience and purpose?
- `hierarchy` — layout, spacing and visual hierarchy: is it obvious where to look and what to do?
- `typography` — type choice, scale, measure and rhythm.
- `colour` — palette, contrast and cohesion.
- `distinctiveness` — does it have a point of view, or could it be any generic template?
- `polish` — finish and detail: alignment, states, consistency, nothing broken or clipped.
- `responsive` — quality of the 390 px layout, including overflow or cramped content.
- `usability` — would the intended user get their job done easily, including accessibility?

Then pick a winner. Prefer a decision; use `tie` only when you genuinely cannot separate them.

Write your verdict to `verdict.json` in the same folder, exactly in this shape, and reply with one sentence:

```json
{
  "winner": "A",
  "confidence": "low | medium | high",
  "reason": "one or two sentences on what decided it",
  "scores": {
    "A": {"fit": 0, "hierarchy": 0, "typography": 0, "colour": 0, "distinctiveness": 0, "polish": 0, "responsive": 0, "usability": 0},
    "B": {"fit": 0, "hierarchy": 0, "typography": 0, "colour": 0, "distinctiveness": 0, "polish": 0, "responsive": 0, "usability": 0}
  },
  "defects": {"A": ["visible problems, if any"], "B": []}
}
```
