# Interface

Detail for S1, S3, S6, S7, S10, S11, B1 to B9, P3 and P4.

## Delete first

Go element by element and ask what goes wrong if it disappears. This is for decoration and repetition. A control, or a fact people decide with, moves to another place and goes in the ledger; it is deleted only with the user's yes. Typical losses nobody misses:

- the sentence under the title that repeats the title;
- the card around a group that already has space around it;
- the tile that counts something nobody acts on, once the user confirms it;
- the icon that repeats the word next to it;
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

## Boxes

Start without cards (S12). A settings group, a form, a summary, statistics or a page section gets a title, space and hairlines. A list of customers, bookings or repairs is rows, even if each one opens. When everything is in a card, no card says anything, and the edges of the page get lost in the edges of the boxes. One giant card around a whole section is the same mistake: remove it.

A card earns its box when:

- people choose by picture or by comparing side by side: products, plans, rooms;
- it floats over something or is dragged: a dialog, a menu, a board;
- it is an alert that must stand out from the rest (S1);
- it is one loose thing inside a flow that can be kept, such as a proposal in a chat;
- it is one thing with its own controls, such as an exercise with its sets. The section that holds several of them gets none;
- the product has already approved it. Its design rules win.

Then all the cards of a group have the same size, and the whole card opens if it opens at all.

Removing the box moves its job to the title. If sections are now hard to tell apart, do not bring the boxes back. Make the difference clear between title and content in size, weight or colour, and leave about twice as much space above a title as below it. Use the same few sizes on every screen of the product (Y1).

Hairlines go only between rows of the same section. A loose action with a line above and another below reads as one more row: give it space and draw it as a button.

Order of tools to separate things: space, alignment, a hairline, a tone step, a box. Use the first one that works. A box inside a box always has a simpler answer: remove the outer one, or turn the inner ones into rows with a hairline between them.

A value on its line does not need a box either: a group with a box per value, inside a box, becomes a heading and rows.

Alerts: an icon, one sentence with what happened, one action. A plain surface or a pale full background with dark text of the same hue. No stripe on the side.

Do not put a border under a wide soft shadow. Shadows are for things that float: menus, dialogs, dragged items.

## Badges and status

Show the state that needs attention and leave the normal one silent. In a list of deliveries where 40 are on time and one is late, only the late one is marked. If people filter by state, state is a column with plain words.

A pulsing dot claims "this is happening now". It needs a connection or a running job behind it, and it stops when that stops. A static label such as "Updated at 14:20" is more honest than a dot that always blinks.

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

## Drawings made with code (S11)

A coding model cannot paint, so when a screen asks for a backpack it builds one from rectangles and curves. It nearly always looks like a toy, and it is one of the clearest signs of a generated page. In this order:

1. The real photo: the user's, the product's, or a free one whose licence you have read.
2. A picture from an image model, if there is one to use. Say what it costs first, and say that it is generated.
3. A 3D render with materials and light, for example with Blender if it is installed.
4. None: the neutral gap below, and say which picture is missing.

Not by default, but a flat drawing can work in a quick demo of a concept, or in a product whose whole look is flat drawing, if it matches the rest in line, colour and detail. Look at it at its real size next to the interface: if it looks worse than an empty gap, remove it.

A chart, a floor plan, a seat map, a diagram and an icon from the set are not pictures of things, and code draws them well.

`examples/screen-after.html` shows its pottery as 3D renders, all at one scale.

## Pictures that are missing (S11)

A list of products, people or places shows their photos. Without one, use a neutral surface of the same size with the initial, the icon of the type or "No photo". A drawn landscape or a gradient looks like a picture and says nothing, and nobody notices that the photo is missing.

## Dialogs

Use one when the person must decide before anything else can continue. Otherwise edit in place, expand the row or open a page. When a dialog needs a second decision, change the content of the same dialog and offer a way back.

Reversible action: do it, then show "Job archived. Undo". Irreversible action: confirm, name the object and its consequence in the dialog, and repeat the verb in the button.

## Loading

- Under about 150ms show nothing.
- When the shape is known, one skeleton for the whole area with the final sizes. It must not appear, turn into another skeleton, and then into content.
- Loading, empty and failed are three different answers. "No repairs yet" appears only when the server has said there are none. A list that starts as `[]` and is drawn before the answer says something false for a moment.
- When only part refreshes, keep the old content and mark the part that is refreshing.
- For long work, say what is running and how much is left if you know it.

## States worth designing

Empty for the first time, empty because of a filter, one item, a thousand items, a name with 80 characters, no permission, no connection, saved, not saved, expired. Each is a sentence and an action, not an illustration. The first empty state says what the person will get here: "Repairs you book appear here, with the day they are due", not "No data".

Inputs keep the same border width and the same height in every state. Reserve the line for the error so the form does not move. Validate when the person leaves the field, not on each key.

## Choices

- One way to switch things on: the same switch everywhere, with the same shape. A checkbox selects; a switch acts at once.
- Available options first, in the order people use them. Locked ones after, visible, with what unlocks them. Hiding them looks like a missing feature.
- A section that does not apply to this account is not shown at all.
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

## Small signs of haste

- A button, tab or menu item keeps its label on one line. Shorten the words before shrinking the text.
- Messages that stack appear in a fixed corner and do not move the ones already there.
- A spinner that appears stays about 300ms, so it does not flash.
- Layers use a few named levels. `z-index: 9999` hides a problem.
- Colours, sizes and fonts come from tokens. A new value goes into the tokens first.
- One hover signal per element.
- A shape that only decorates is hidden from assistive technology.
