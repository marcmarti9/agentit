# Interface

Detail for S1, S3, S6, S7, S10, S11, B1 to B9, P3 and P4.

## Delete first

Go element by element and ask what goes wrong if it disappears. This is for decoration and repetition. A control, or a fact people decide with, moves to another place and goes in the ledger; it is deleted only with the user's yes. Typical losses nobody misses:

- the sentence under the title that repeats the title;
- the card around a group that already has space around it;
- the tile that counts something nobody acts on, once the user confirms it;
- the "View" link on every row, once the whole row opens the same thing;
- the badge that every item carries.

Do not fill the space you gain. Give it to the content that stays, or let the page be shorter.

## The ledger (P4)

Before removing anything a person could click or read to make a decision, write a line:

| Was | Now | Checked |
| --- | --- | --- |
| "Export" button in the header | Menu of the table, "Export as CSV" | Opened it, file downloads |
| Column "Created by" | Inside the detail of each job | Shown for a job with and without author |
| Weekly summary tile | Deleted, agreed with the user | - |

Hand it over with the work. A cleaner screen that lost a function is a regression.

## Before and after, without losses (P4)

- **How much to change.** A screen with signs everywhere gets the full pass, and its direction is agreed first in a few lines. A good one with two or three gets those two or three. A healthy one stays as it is: say so.
- Before editing, list every link, button, field, handler, route and test id of the screen. After it, look for each one. What is missing is restored or goes in the ledger with its yes.
- A control used every day keeps its place, its gesture and its address unless the user agrees to move it.
- After deleting, remove what only that thing used: the empty wrapper, its margin, the import, the state, the query, the translation key, and the hidden starting state of an animation that is gone. Search the project first.
- For a large job, ask for a review by someone who did not build it, or a separate agent with only the pictures and the page: at most eight findings in order, and the question "what did the old one do better?".
- Try the main task as three people: someone new, someone in a hurry with one thumb or only the keyboard, and someone with very large text or a screen reader.
- To close a review, take new captures and mark each finding solved, partly solved or not solved. What the person who fixed it says is not proof. Name anything the fix broke, and stop when a round solves nothing.
- A capture counts only if it is newer than the last edit, starts at the top, shows the right screen and is not blank or half loaded. A saved picture found in the project may be old: compare it with the code first.
- When you write a project's rules from its screens, list the faults apart. A fault written down as a rule is copied into everything that comes after.

## Boxes

Cards are not bad; too many are (S12). When everything is in a card, no card says anything.

| Card | Title, space and hairlines |
| --- | --- |
| A thing that stands on its own: a contact, a product, a plan, a booking | A whole section: settings, a form, a summary |
| Figures that have nothing to do with each other | Figures that add up or are compared |
| One thing with its own controls, such as an exercise with its sets | The section that holds several of them |
| Something that floats or is dragged: a dialog, a menu, a board | A long list people run down: movements, history, messages |
| An alert that must stand out (S1), or a proposal in a chat that can be kept | A box around another box |

Ask what the reader would understand without the box. Two unrelated figures on the same line, with one hairline under both, look like a pair: give them back their cards. One giant card around everything says nothing: remove it. If the owner likes the cards a screen has, they stay.

All the cards of a group have the same size, and the whole card opens if it opens at all.

Where there is no box, the title separates. Make the difference clear between title and content in size, weight or colour, and leave about twice as much space above a title as below it. Use the same few sizes on every screen of the product (Y1).

Hairlines go only between rows of the same section. A loose action with a line above and another below reads as one more row: give it space and draw it as a button.

Order of tools to separate things: space, alignment, a hairline, a tone step, a box. Use the first one that works. A box inside a box always has a simpler answer: remove the outer one, or turn the inner ones into rows with a hairline between them.

A value on its line does not need a box either: a group with a box per value, inside a box, becomes a heading and rows.

Alerts: an icon, one sentence with what happened, one action. A plain surface or a pale full background with dark text of the same hue. No stripe on the side.

Do not put a border under a wide soft shadow. Shadows are for things that float: menus, dialogs, dragged items. All shadows on a screen fall the same way.

Two bordered boxes that touch share one line. Two lines together look like a mistake.

## Badges and status

A "Delete" in every row stays neutral; red is for the dialog that confirms it. A column of red words looks like a column of errors.

Show the state that needs attention and leave the normal one silent. In a list of deliveries where 40 are on time and one is late, only the late one is marked. If people filter by state, state is a column with plain words. "Sold out", "closed" or "missed" is grey, not red, unless someone has to act.

A pulsing dot claims "this is happening now". It needs a connection or a running job behind it, and it stops when that stops. A static label such as "Updated at 14:20" is more honest than a dot that always blinks.

Rows that all say the same become one sentence: "Open every day, 8 to 20", not seven lines.

## Rows

- The row opens the main thing. One link covers it, so it can be opened in a new tab and reached with Tab once.
- The cue is always visible, such as a chevron. A pointer cursor is not a cue on a phone.
- The row highlights under the pointer, with keyboard focus and while pressed. Put the hover style inside `@media (hover: hover)`, or it stays stuck after a tap.
- A total or a fact that opens nothing has no chevron and no highlight.
- Checkbox, switch and menu sit above that link and keep their own click.
- A disabled control has no hover style, says why it is disabled and does not let the click fall through to the row.

```css
.row { position: relative; }
.row a::after { content: ""; position: absolute; inset: 0; }
.row :is(button, input, label) { position: relative; z-index: 1; }
```

A disabled button lets the click pass in some browsers. Keep it in the layer above, wrapped in an element that takes the click.

## Button, row or underlined text (B9)

| What it does | Shape |
| --- | --- |
| Shows more, opens a list, goes to another screen of the product: "Ver más", "Ver todos", "Ver tu plan" | A secondary button, or a row with a chevron |
| Opens a document or a reference: terms, privacy, help, an external site | Underlined text |
| A link in the middle of a sentence | Underlined text |
| A figure people can open | The row or tile that holds it, never the number underlined |

A quiet button is enough: a border, the size of the other buttons, no accent. If a card ends in a line of underlined text, that line is a button or the card itself opens.

## One primary button (B2)

Count every filled button in the view, the header's too. Keep the one for the usual next step and draw the rest quieter.

## Success messages (T2)

A switch that is now on, a row that left the list and a name that changed in place are their own confirmation. A message is for what happens out of view or takes time: an email sent, an export being prepared, a change that could not be saved.

## Arrows (B9)

An arrow beside the words of a button adds nothing: the button already says it can be pressed. Remove it. A row that opens another screen keeps its chevron (B1). What leaves the site is not a button but a link, and it shows that it leaves. Choose what tells the most: the logo or icon of the destination, its domain, a small picture of what is there, an underline of its own, or ↗. One page does not need the same mark everywhere. An icon-only button, such as previous and next, keeps its arrow and has a name.

## Pictures: photos first, nothing made with code that looks fake (S11)

Pictures matter. A page about food, a place, a product or people with no photo is as weak as one with a fake. A coding model cannot paint, so when a screen asks for a backpack it builds one from rectangles and curves, or from cubes and spheres in Blender. It nearly always looks like a toy, and it is one of the clearest signs of a generated page. In this order, going to the next only when the one before is not possible:

1. **Their own photos.** Look in the project, on their current site and in what they sent. Ask for them.
2. **A free photo of the right thing.** Search as below. This is what most pages without their own photos need.
3. **An image model,** if there is one to use. Say what it costs first, and say that it is generated.
4. **3D,** only for what no photo can show: an object people turn or open, a place that changes with the hour or the data, something that does not exist yet. Having Blender on the computer is not a reason. What looks false is the model, not the program: start from scanned objects, materials and light, such as those of [Poly Haven](https://polyhaven.com) (CC0), not from shapes built by a script. Put the render beside a photo of the same thing: if it looks like a toy, plastic or a game, it does not go in.
5. **None:** the neutral gap below, and say which picture is missing.

Finding a free photo:

- [Openverse](https://openverse.org) and [Wikimedia Commons](https://commons.wikimedia.org) can be searched without an account, also through their APIs, and give the licence of each picture. [Unsplash](https://unsplash.com) and [Pexels](https://www.pexels.com) have their own licences.
- Which licence, best first. **CC0 or public domain:** no conditions. **Unsplash or Pexels:** free on a business page, not to resell the photo itself. **CC BY:** the page names the author, the photo, the licence with a link, and says it was changed if it was cropped, cut out or recoloured.
- **CC BY-SA** also makes you share your changed version of the photo under the same licence. Leave it for when nothing above will do, and tell the user. **NC** (no business use) and **ND** (no changes) do not go in work for a client. No licence written down means no permission.
- A licence covers the photo, not what is in it: a face you can recognise, a brand or a work of art needs its own permission.
- Search for the exact thing ("clay pot on a wheel"), not the mood ("craftsmanship"). Open several and choose with your eyes: light, sharpness, room for the words, no other brand.
- Save the file in the project at the size it is used, never linked from the other site. Write down its address, author and licence.
- A free photo sets the scene. It is not their shop, their dish or their team, so no caption says that it is, and the user is told which ones to replace.
- With no network, say so and leave the gap. Do not fill it with a drawing or a model. The large scene of a brand page is the exception ([layout.md](layout.md), Brand pages).

Not by default, but a flat drawing can work in a quick demo of a concept, or as the illustration of a brand when it has a style of its own (a tile panel, a woodcut, a sign), is rich in detail, and the type and the borders of the page belong to it. A lone object made of simple shapes is not that. Look at it at its real size next to the interface: if it looks worse than an empty gap, remove it.

A chart, a floor plan, a seat map, a diagram and an icon from the set are not pictures of things, and code draws them well.

`examples/page-with.html`, `screen-with.html` and `phone-with.html` are built on free photos, cut out or cropped, with their credits.

A picture has to belong to the page: no rectangle of another white or black around it, its edges faded or its background matched, and no colour over it so strong that nobody sees what it shows. In one scene everything tells the same story: the customer, the number and the amount on the phone are those on the screen behind.

Photos seen together look like one set: similar light, distance and colour, and suited to the background. A bright daylight photo on a dark page looks like a hole.

A picture shows what the words beside it claim: this model, in a colour that is sold, doing that thing. Another maker's product cannot stand in for it. Use each photo once per page. Never stretch one past its own pixels: look at the large ones on a sharp phone screen. When an edge cuts a picture, the part it is there to show stays whole, and the cut is clear, not by a sliver.

Look at a generated picture at full size before using it: hands holding something, the text on signs in the background, repeated faces, skin like wax, a yellow tint over everything, ears and glasses that do not match. Then look at how the scene works, which is what fails last: shadows that point different ways, a mirror or a window that shows something else, stairs that go nowhere, a door handle beside its hinge. In a generated video, look for things that change shape or vanish, walls that shimmer, feet that slide, and lips out of step with the voice. If one fails, make it again or do without. Never a generated face as a customer, a colleague or a review (T7).

## Pictures that are missing (S11)

A list of products, people or places shows their photos. Without one, use a neutral surface of the same size with the initial, the icon of the type or "No photo". A drawn landscape or a gradient looks like a picture and says nothing, and nobody notices that the photo is missing.

## Logos

A logo is a drawing that can be used, not a picture of one on a shop front. Before handing over or accepting one, check that there is a vector file, a flat version, a one-colour version and one for small sizes; that it can be read at 24px; and that shapes meant to be equal are equal. A symbol any company in the trade could use (a flame for a gym, a shield for a bank) is the same slop as a template.

## Dialogs

- A menu, a date picker or a tooltip is not cut by the box it sits in: open it above everything (`<dialog>`, `popover`), not inside something with `overflow: hidden`.
- Never one dialog on top of another. Use a second step in the same one, or a page.
- An open dialog takes the focus, keeps Tab inside, closes with Escape and gives the focus back.
- In one that deletes, the focus starts on the safe choice, so a quick Enter destroys nothing.
- Before confirming a move, show what else it changes: the slot it frees, the one it fills and any clash.

Use one when the person must decide before anything else can continue. Otherwise edit in place, expand the row or open a page. When a dialog needs a second decision, change the content of the same dialog and offer a way back.

Reversible action: do it, then show "Job archived. Undo". Irreversible action: confirm, name the object and its consequence in the dialog, and repeat the verb in the button.

## Loading

- Under about 150ms show nothing.
- When the shape is known, one skeleton for the whole area with the final sizes. It must not appear, turn into another skeleton, and then into content.
- Loading, empty and failed are three different answers. "No repairs yet" appears only when the server has said there are none. A list that starts as `[]` and is drawn before the answer says something false for a moment.
- When only part refreshes, keep the old content and mark the part that is refreshing.
- For long work, say what is running and how much is left if you know it.
- Long work can be stopped, and says "Stopping" until it has stopped.
- What is ready appears without waiting for the rest. If one part fails, the message and the way out stay in that part.
- What refreshes in the background never takes the focus or moves what is being read. A panel opened again still has what was in it.

## States worth designing

Empty for the first time, empty because of a filter, one item, a thousand items, a name with 80 characters, no permission, no connection, saved, not saved, expired. Each is a sentence and an action, not an illustration. The first empty state says what the person will get here: "Repairs you book appear here, with the day they are due", not "No data".

Inputs keep the same border width and the same height in every state. Reserve the line for the error so the form does not move. Validate when the person leaves the field, not on each key. A field passed with Tab and left empty is not an error yet. Once an error shows, it goes as soon as the value is right.

## Forms

- Every field has a visible label. The text inside it disappears on typing, so it only shows a format: "name@company.com".
- The send button works from the start. If something is wrong, sending says what, keeps what was typed and moves to the first field to fix. It is blocked only while it sends, so ten quick presses create one order.
- Paste is never blocked, not even in passwords and codes.
- Accept what people type: spaces in a phone or a card, hyphens, accents, apostrophes, one-word names. Clean it in the code.
- Say what is optional or required, and any limit ("up to 5 photos, 10 MB each"), before sending. A rejected file says which one and why.
- Never ask twice. What was chosen in a search bar or an earlier step arrives filled in.
- With several errors, the top says how many and links to each. An error stays until it is fixed; only small confirmations leave by themselves.
- Passwords can be shown, and password managers work.
- An exact count (guests, seats) is a number field, not a slider.
- Where Enter sends, it does not send while someone is composing Japanese, Chinese or Korean, and there is also a button. Text typed while the last message is being sent is kept.
- Half-written work survives. Leaving a long form, reloading or taking a call does not lose what was typed.
- **A form with nothing behind it does not say "Sent".** In a demo it says "Nothing was sent: this form is not connected yet", and the handover names what is missing. The same for a payment, a booking or a sign-up.
- What cannot be undone asks once and names the object. What can be undone offers "Undo" and does not ask.

## Choices

- One way to switch things on: the same switch everywhere, with the same shape. A checkbox selects; a switch acts at once.
- Available options first, in the order people use them. Locked ones after, visible, with what unlocks them. Hiding them looks like a missing feature.
- A section that does not apply to this account is not shown at all.
- A control that changes almost nothing when used is not needed: write the options in a line.
- An action that is not allowed is stopped by every way in: the button, the menu, the shortcut and the address.
- Long settings: a summary line per group and the detail behind it.
- A long list on a summary screen: the few rows that matter most now, usually three to five, and a button that says how many are left, "Ver 24 más". It opens in place and the rows already read do not move. If only one or two are left, show them all. A screen whose job is the full list has a search and pages instead.

## Offers (B7)

Selling a plan or an extra is the one part of a product allowed to call attention. It may use the accent as a background, repeat its button and appear before the person can use what it sells. The limits:

- One offer per screen. Its button may appear again next to the locked feature it unlocks, with the same words.
- It covers nothing the person is doing and does not interrupt a step. No dialog on arrival.
- It says what they get and what it costs, with real figures. No countdowns, no invented scarcity.
- The filled button stays with the task when there is one (B2).
- Closed means closed: it does not come back on the next visit. The locked feature stays visible in its place.

## Browser surfaces

Style the scrollbar to the palette and keep it thin, including inside menus and tables. If you reserve its space with `scrollbar-gutter`, paint the header and the page background under that space, or a strip of another colour appears at the edge. Set the focus ring, the selection colour and `color-scheme`. Put `accent-color` on native controls you keep.

## What the web already gives

- An action is a `<button>` and a destination is an `<a href>`. A `div` with a click cannot be reached with the keyboard.
- Zoom stays on: no `user-scalable=no`, no `maximum-scale=1`.
- The content is there without waiting for a script. If a block starts hidden until something runs, one failure leaves the page blank.
- Back returns to the previous view, and opening in a new tab works. Closing a dialog returns the focus to where it was.
- After an error, a form keeps what was typed.
- Going back restores the place on the page and what was typed, not only the filters.
- A picture that says something has a description; one that decorates has an empty one.
- A change of count, state or error is announced to screen readers as a whole phrase, without moving the focus.
- The order of Tab is the order of reading, and a first link skips the menu.
- A video, a canvas or a 3D piece has a still image that stays if it fails. No play button without a video.
- Someone who writes to an AI is told so. A demo with prepared answers says it is one.
- A control you build yourself, such as a slider, works with the arrow keys and announces its value.
- The browser console shows no errors when the page opens and during the main task.
- Nothing of the starter project is left: its page title, its favicon, its colour, "Lorem ipsum", "Built with".

## Small signs of haste

- A button, tab or menu item keeps its label on one line. Shorten the words before shrinking the text.
- Messages that stack appear in a fixed corner and do not move the ones already there.
- A spinner that appears stays about 300ms, so it does not flash.
- Layers use a few named levels. `z-index: 9999` hides a problem.
- Colours, sizes and fonts come from tokens. A new value goes into the tokens first.
- One hover signal per element.
- A shape that only decorates is hidden from assistive technology.
- The year in the footer is this one.
