# Layout

Detail for L1 to L10.

## App screens

People come back to these every day. Familiar beats original.

1. Write the question the screen answers: "Which repairs are late?" The biggest thing on the screen answers it.
2. Put the most frequent action one click away, next to that answer.
3. Order the rest by how often it is needed. What is used once a month goes to a menu.
4. The title is a noun, at 20 to 24px. No hero, no greeting, no banner.
5. Use the width. A table that cuts names while half the screen is empty has the wrong layout.

The person always knows where they are: the menu marks the section, a process says which step this is, and a fact from step 1 that is needed in step 3 is shown again.

Text lines up with text: the label inside a button or a field, set back by its padding, can fall on the same line as the titles. Icons of different widths share a centre line, and what ends a row shares the right edge. If one of ten is off, move that one, in the shared padding, not with a margin of its own.

Neighbours align: titles on one line, columns on one line, actions on one side. Put the padding on the container, not on each child. Equal items have equal size; different items do not have to be forced into equal cards.

Screens of one product are neighbours too (L3). Open them one after another and compare: title size and alignment, row shape, the way a time is written, and the main button's height, shape, words and place. Fix the shared component, not each screen (P3).

## Width and edges

- One container sets the width for every page of the product. Tabs and sections do not set their own.
- Check by switching tabs and comparing the left and right edges of the content, in pixels. Reserve the scrollbar (`scrollbar-gutter: stable`) so a long page does not shift it.
- Making widths equal never takes space from content that needs it. A screen with a preview, a wide table or an editor uses the full width, and so may a long read use its own. Write the exception next to the code.
- A list with three or more values per row is a table or a grid with shared columns. A row that sizes its own columns puts each value at a different x.
- In a form, fields share the left edge, width, height and the gap between them, and the button starts on the same edge. Measure with `getBoundingClientRect`; a few pixels are seen but not located by eye.

## Pages that explain or sell

- The first screen says what it is, for whom, and what to do. The name of a competitor should not fit in the sentence.
- **Decide the visitor's job first**: book, buy, visit, attend, hire, sign up. Use the parts that trade already has (a menu, a timetable, a programme, a price list) and end on that action or on the address and hours. An email sign-up closes a page only if there is something to send regularly.
- A business with a door puts a hard fact on the first screen: price, place, date or today's hours. One real limit, said plainly ("closed on Mondays", "iPhone only"), saves a wasted visit.
- Read only the headings, in order. Each follows from the one before. Two that could change places are a list: join them.
- If the page follows one case, such as an order, it is the same one all the way: same name, same amounts, only its state changes.
- Show the real product, the real place or the real object, large. If the product runs, open it and take the pictures from it: the main screen, a detail, the phone. Check each one for names, emails, keys and test data before publishing. If you have no picture, use words and space. Never a blob, a robot, a stock illustration or a fake dashboard of grey bars.
- Two sections of photos in a row look like a stock gallery. Between them goes something only this business has: a large real figure, the timetable, the price list.
- Let people try one real part of the product if it helps them decide: a price that changes with the quantity, a timetable they can filter. With the real figures, or not at all.
- A technical-looking detail is true or it goes: measurements, coordinates, a map, a status line, code that works when it is copied.
- No words, buttons or logos inside a generated picture. Text is real text over or beside a clean image, so it can be read, translated and clicked.
- Do not draw a fake browser, phone or terminal around a picture.
- A picture of the product has text that can be read at the size shown. Show the part being discussed, not the whole app made tiny, and stick nothing around it.
- If the price can be monthly or yearly, each option says what is really charged and when, and the true saving.
- One main action. A second one only if it is really different.
- Order the sections by the doubts a buyer has, not by the usual list of hero, logos, three features, quote, prices and call to action.
- Go down the page one screen at a time at 1440. Each screen has something large enough to deserve it. A title and one line beside an empty half need a bigger picture, larger words or joining the next section, never filler text.
- Neighbouring sections have different shapes because their content is different. If you have two reasons, show two.
- Centre one short moment at most. Long text and lists align left.
- No row of customer logos, reviews, seals or user counts unless they are real and you can say from where (T7).
- Questions people really ask, or no FAQ. One that repeats the page is filler.
- Section labels above headings add nothing. The heading does the work.
- A fact you do not have is shown as missing, "Place to be announced", and goes in the handover. More than two, and the page is not ready to publish.
- Prices, limits and conditions are complete. A page can be short without hiding what people need to decide.

## Instead of the template (L7)

Do not swap one decoration for the next fashion: grain, a bento grid or neon in place of a gradient is the same slop a year later. If only a URL or a screenshot exists, rebuild the original faithfully first, so there is a true "before" and no function is lost, and then change it.

Removing every sign leaves a tidy page that could belong to anyone. Fill it with something of this product:

- the thing it produces, at a readable size;
- its real units and words: slots, looms, berths, covers;
- the shape its data has: a tide table, a seating plan, a route;
- one detail repeated with sense, such as the way it writes job numbers.

Often the quickest way is one strong photo: the moon on the page of an observatory, the pot on the page of a pottery. One, large, real (S11) and of the thing itself, first in the screen, with the title, the date and the button next to it. The paragraphs that described it are then not needed. In a tool, the anchor is the work: the plan, the map, the day.

Cleaning is half of the work. If the "after" is white, grey and tidy but the "before" was easier to remember, it lost its character: give it back with the content, not with decoration. `examples/screen-with.html` does it with the sky itself: each thing to look at stands as high as the time it has left.

A brand page needs the character of the house, not only its goods. Good photos cut out on a flat colour, with a price and a button, are a shop shelf: clear, and anyone's. In `examples/page-*.html` the page made without this skill is the better one: its tile oven, its large name and its year could only be that bakery. Decide first what the place is like (its building, its trade, its age, its lettering), make one large piece out of it, and let the photos of the goods come after or live inside it.

Test: put the closest competitor's name on the page. If nothing else has to change, L7 is still missing. One such part is enough. The rest of the screen stays quiet.

When one section is weak, bring it up to its neighbours with what the page already has: one clear move, such as a larger picture or figure, and calm around it. Not five small effects. Hide the words: the structure should still say what matters.

## Spacing

One scale, such as 4, 8, 12, 16, 24, 32, 48, 64. Give everything room (L2): 8 between a control and its neighbour, 12 or 16 under a header line before the content, 24 to 48 between blocks. A button squeezed into a header line and resting on the card below needs a taller line, not a smaller button. More than the next step up is a hole. Less space inside a group than between groups, and more above a heading than below it. In a form: 8 from a label to its field, 16 to 24 to the next field, 40 or more to the next group. With the same gap everywhere, nobody can see what goes with what. When a gap comes out wrong, look for the usual causes: an empty wrapper that still counts in a `gap`, a `min-height` kept for something hidden, two paddings adding up. Inside anything with a border or a fill, 12 to 16 between the edge and the text, never under 8; between the text and the edge of the screen, 16. Odd values such as 13px are allowed when they correct an optical error, not by accident.

## Controls and the text beside them (L2, L4)

A box of "Quick actions" makes people match each button with what it changes further down. Put "Change" on the row of the plan and "Replace" on the row of the card, and the box is not needed.

When a control leaves its text a thin column, the control is too wide. Three options side by side in every row become a menu that shows the chosen one, and the explanation fits in one line. With room to spare, or when seeing all the options matters, they stay side by side.

## The address (B8)

What the person chose, such as filters, order, tab, page or search, goes into the address: `/bikes?type=cargo&max=900`. Reloading, going back and sending the link then show the same list. Only choices: never personal data, a key or a half-written text. In a native app, the same state comes back when it is opened again.

## Air (L10)

This matters more than any other layout rule. Every gap can be right and the screen still be too full. Gaps are about two neighbours; air is about how much is on view at once. In this order:

1. Count what competes for the eye without scrolling: blocks, filters, buttons, and facts in each row.
2. Keep what answers the screen's question and what is used on most visits.
3. Organise the rest so that only one part is on view: today and the other days one press away, one project, one step, one question. Group what is left under names people use. Two or three facts per row are usually enough, and a row opens with everything else.
4. Put away only what is rare: import, export, print. A "Ver más" button, a menu or a "Filter" that hides the same pile is not air. Opened, it is as crowded as before, and closed, nobody knows what is there.
5. Then share out the space with the scale above.

Spreading the same pile wider only makes it longer. Deleting functions is not air either: the ledger says where each one went (P4). A tool for experts who compare many values, such as a parts table, may be dense on purpose. Then the density is in the table, and what surrounds it stays quiet.

Look at it at 1440 and at 375. If you cannot say which part you saw first, it is still too full.

## Jumps

- Give images and embeds `width`, `height` or `aspect-ratio`.
- Keep the line for an error or a hint.
- Show selection with colour or a mark. Bold makes the word wider and pushes its neighbours.
- Keep a button's width while it changes to "Saving".
- Messages that appear and go do not push the content.
- A sticky header must not cover the target of an anchor.
- Text can be read while its font arrives (`font-display: swap`), with a fallback of similar size so the lines do not move. Load only the weights in use.

## Widths to look at

320, 375, 768, 1024, 1440 and the widest one your users have. Look for sideways scrolling, buttons in two lines, words cut in half, orphan cards, a header that ends before the edge. On a very wide screen a page that sells keeps its content width and the margins grow; a tool uses the width (L9). Use `minmax(0, 1fr)` for grid columns with long content or images, and avoid `100vw`.

Long words in large titles need `overflow-wrap: break-word`. Titles in capitals, if the brand has them, need line height of 1 or more when they wrap.

## Scrolling and focus

- The page scrolls as the browser does. Nothing takes over the wheel, the keys or the search. No scroll area inside another that moves the same way.
- Changing a tab, a filter or a page of results does not jump to the top.
- A sticky bar never covers text, controls or whatever has the keyboard focus, and it steps aside while the same button is already in view.
- A box is as tall as its content. Chips and tags wrap.

## Desktop apps

Show the usual shortcut beside its action. The window opens as it was left, and a bar you draw yourself still drags it. Controls of 32px are fine for a pointer alone; on the web, 24 is the least.

## Building from a picture

When there is a mock-up, a screenshot or a generated design, it is the specification: read its words, sizes, gaps, colours and order before writing code, then put both side by side. The usual fault is drift: large type becomes ordinary, generous space closes up and a special section turns into three cards. If a detail cannot be read, ask for a larger picture of that part; do not guess.

## Slides, covers and banners

Slides are read from far away: larger text and fewer things than a page. On covers, banners and posts, keep words and buttons near the centre, because each platform cuts or covers the edges.

## Header, footer and media

- The header holds the few places people go. The footer holds what is true for this business: address, hours, legal text. Four columns named Product, Company, Resources and Legal need four columns of real links.
- A second sticky bar sits below the first one, not at `top: 0`.
- The first large image loads first; lazy loading is for what is further down.
- Video starts muted, or when someone presses play. It has a poster and controls. Anything that moves for more than 5 seconds can be paused, and stops when it is off the screen.
- A photo is large or it is not there: about half the width, cropped to one subject. A set of products may be smaller. If the page loses nothing without it, take it out.
- An animation library or a 3D scene is worth its weight only if people can handle what it shows. A photograph or a few lines of SVG usually do.
- Text over a photo goes on its calmest part, and only what is behind the words is darkened or lightened. If the photo has no calm part, the text goes beside it.
- Sound starts only when someone presses play, and stopping it is as easy.
- Spoken video has captions. A long intro can be skipped.
- Every page has its own title, and a shared link shows the right title and picture.
- A help page ends with a way to reach a person.
- Do not use as decoration symbols that carry a political, religious or military meaning.

## Printed pages

An invoice, a quote, a ticket or a booking gets printed or saved as a PDF. Without menus or buttons, with what was folded now open, dark text on white, the full address of a link that matters, and no table row or block cut between two pages.

## Prototypes

The most common fault of a prototype is its own notes on the screen: "to be confirmed", "proposal", the number of a question, the name of whoever asked for it. They go in the handover (T7).

## Brand pages

A page that presents a company, a person or a product may be loud. Floating shapes, a different colour per section, letters that fill the screen and movement on touch are fine when they repeat with one idea behind them: the same family of shapes, the same few colours, the same way of moving. That is a style. Slop is the same decoration dropped in with no link to anything else on the page.

Building one from nothing, in this order:

1. **Write the house in three lines** before any part of the page: what the place is made of, how the trade looks and sounds, and what only this one has (its year, its people, its street, an odd rule). Only from what you were given; what you add is style, not facts.
2. **Choose one world and stay in it.** A material or a way of printing that the trade already has: a painted sign, a ticket, a tile, a label, a chalk mark. The lettering, the borders, the list and the footer all come from it, not only the first screen.
3. **The first screen is the house, not its stock.** One large piece, about half of the screen or more, with the name big, one hard fact and one or two buttons. The row of products with prices, the calendar and the form start below it. If the first screen could be the ordering screen of an app, start again. The main button is seen whole when the page opens, also on a laptop 800px high or less and on a phone: make the large piece smaller before pushing the button out.
4. **The large piece is a scene, not a row of objects.** Things are where they live, with depth, light and something cut by the edge. A good real photo of it and a rich illustration in the world of step 2 are worth the same here: take the one that has more of this house. Either beats loose objects stuck on a flat colour. A simple flat drawing of one object, such as a cone with three scoops, is neither.
5. **Then the functions,** as easy as in any tool, dressed in the same world.
6. **The idea serves the business.** What a customer comes for has its own visible section: what it offers, prices, hours, how to get there, how to book or call. If the facts were not given, the section is there with its gaps marked, and the handover lists them. A hut called after the wolf needs its beds and its path on the page, not an essay about wolves.

Test: cover the name. Can someone still tell the trade, and that this is not the one across the street?

Improving one that exists, from inside its style:

- Keep the shapes and the colour. Move the one that crosses a word, fix the contrast that fails, drop the size that is nearly another size.
- Loops are slow, use transform, stop with reduced motion and never sit behind text being read.
- If a block looks empty without its shapes, the shapes were doing a job.
- Its forms, prices, checkout and legal pages are tools: there the rules apply as written.

Findings worth reporting here are usually small: capitals set by CSS, an arrow too many, two sizes that look alike, a button that does not say what it sends.
