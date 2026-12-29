# Mobile

Detail for L8 and for native apps.

A phone screen is another composition, not a narrow desktop.

## Order

- The main task first. What sat in the sidebar moves to a menu, a tab or the end, and the ledger says where.
- One column. A table becomes rows with the two values that matter and the rest inside.
- If a table must stay a table, it scrolls inside its own box, with the first column fixed and an edge that shows there is more.
- The main action can stick to the bottom if it does not cover content, and it respects the safe area.

## Touch

- Targets of at least 44 by 44, or 48 on Android, with 8 between them. The icon can be small; the area cannot.
- Nothing depends on hover. Tooltips with important text become text or open on tap.
- Every gesture has a visible alternative. Dragging a slider moves it, and swiping across it still scrolls the page. A narrow window does not prove it: say on what it was tried.
- Answer the press at once, by colour, without moving the neighbours.
- Fields use the right keyboard (`inputmode`, `autocomplete`) and 16px text.
- The keyboard must not hide the field or the button.

## Tablet

Not a stretched phone. From about 768, use the width: the list and its detail side by side, the menu at the side, and both orientations.

## Text

- Buttons stay in one line. Shorten the words before the font.
- Titles wrap at two lines. Long words break instead of leaving the screen.
- Check with the system's large text setting.

## Native apps

- Use the platform's navigation, sheets, pickers, switches, share and back. A redrawn system control is always a little wrong.
- The icons of the platform, not emoji.
- One accent and one grey family through the whole app, one radius rule.
- Skeletons only for shapes you know. Refresh a part without covering the whole screen.
- Things that follow the finger start from the finger's position and speed. Everything else is under 300ms.
- Haptics confirm something important, never decorate a scroll.
- Test on a slow, real device, with a release build.
- Onboarding asks for what it needs when it needs it. No three slides of benefits.
