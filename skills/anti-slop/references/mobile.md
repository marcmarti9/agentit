# Mobile

Detail for L8 and for native apps.

A phone screen is another composition, not a narrow desktop.

## Order

- The main task first. What sat in the sidebar moves to a menu, a tab or the end, and the ledger says where.
- One column. A table becomes rows with the two values that matter and the rest inside.
- If a table must stay a table, it scrolls inside its own box, with the first column fixed and an edge that shows there is more.
- The main action can stick to the bottom if it does not cover content, and it respects the safe area.
- A full-height screen measures what is visible (`100dvh`), so the browser's bar does not hide the button.
- The result stays in view beside the control that changes it. A few options with pictures go in one row, small, so they can be compared.
- Each photo is looked at in its phone crop: the subject is still there, or it gets its own crop.

## Touch

- Targets of at least 44 by 44, or 48 on Android, with 8 between them. The icon can be small; the area cannot.
- Nothing depends on hover. Tooltips with important text become text or open on tap.
- Every gesture has a visible alternative. Dragging a slider moves it, and swiping across it still scrolls the page. A narrow window does not prove it: say on what it was tried.
- Answer the press at once, by colour, without moving the neighbours.
- Fields use the right keyboard (`inputmode`, `autocomplete`) and 16px text.
- The keyboard must not hide the field or the button.
- A drag that is interrupted (a second finger, a call, letting go outside) ends cleanly, and the next one works.

## Moving through an app

- Going deeper adds a screen; moving on replaces it. After signing in, paying or finishing, Back does not return there.
- A task on its own (write, edit, pay) opens over the rest with its own Cancel and Done. A short interruption is a sheet.
- If signing in was needed for an action, the person comes back to that action, and it is done.
- Back first closes a selection or a search. It is held only while something that cannot be undone is being sent, or work would be lost.
- Each tab keeps its place. Pressing it again goes to its start. Tabs do not slide sideways.
- Opening the app does not flash the sign-in screen to someone already signed in.
- Two quick presses send once and open once.
- Coming back from another app, everything is as it was. Without a connection, an action waits and says so, or fails and says so.
- Walk through it three times: doing everything right, skipping all that can be skipped, and trying to break it. Record it, and watch the keyboard open and close.

## Tablet

Not a stretched phone. From about 768, use the width: the list and its detail side by side, the menu at the side, and both orientations.

## Text

- Buttons stay in one line. Shorten the words before the font.
- Titles wrap at two lines. Long words break instead of leaving the screen.
- Check with the system's large text setting.

## Native apps

- Use the platform's navigation, sheets, pickers, switches, share and back. A redrawn system control is always a little wrong.
- The icons of the platform, not emoji. In the tab bar, with their word.
- One accent and one grey family through the whole app, one radius rule.
- Skeletons only for shapes you know. Refresh a part without covering the whole screen.
- Things that follow the finger start from the finger's position and speed. Everything else is under 300ms.
- Haptics confirm something important, once per action, never decorate a scroll.
- The app's icon is judged at 60px, among others. Pictures made for one app share light and palette, and cut-outs have no halo when enlarged.
- Test on a slow, real device, with a release build.
- Onboarding asks for what it needs when it needs it. No three slides of benefits.

### iPhone and iPad

- Two to five sections in the tab bar. Tabs are places, never actions, and the main ones are not behind a menu icon.
- Going back by swiping from the edge always works, also with a back button of your own.
- Large title on the first level, small one further in. Settings in grouped lists, not in a pile of cards.
- Text uses the system's styles, so it grows with the person's setting. Colours are the system's (label, background, separator) plus one tint for what can be pressed.
- The glass of the system belongs to bars and sheets. Content stays opaque.
- Nothing to press under the home bar or the camera cut-out. Try the smallest iPhone, the largest text and, if there is an iPad version, half the screen.

### Android

- Three to five sections in the bottom bar; on a tablet, a rail at the side.
- The system's Back always works, and it is held only when work would be lost.
- One floating button at most, and only if the screen has one clear action.
- Text in `sp`, colours by role (`primary`, `surface`), never by hand. If the theme still has `Purple40`, nobody has chosen a colour.
- No iPhone switches, menus or back arrows. The brand's colour goes before the wallpaper's, unless the owner wants the other.
- Short messages at the bottom, with Undo when it can be undone. Try it with the font at 200%.

### Lists and speed

- A long list draws only the rows in view, and each row has a stable identity.
- An app that is slow or fails is worse than an ugly one. Reading the code only gives suspicions: until it is measured on a real device, say "speed not measured".
