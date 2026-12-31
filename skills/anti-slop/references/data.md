# Data

Detail for D1 to D5, T12 and Y5.

## Figures

Before drawing a tile, finish this sentence: "If this number changes, the person will...". No ending, no tile. Four tiles on top of a screen are usually there because the template had four.

A figure is a label, a number with its unit, and a comparison with its period: "18 repairs, +20% on last week", with the difference too if it helps: "3 more". The percentage is the preferred comparison and always names what it is against. Leave the comparison out when there is nothing fair to compare with; over zero there is no percentage, and over a handful write the difference. No icon in a circle, no miniature chart, no arrow without words. Green and red mean good and bad, not up and down.

## Truth

- The same fact in two places comes from one variable.
- Parts add up to the total as displayed, after rounding.
- Zero is "0". Missing is "No data". Not finished is "In progress". They never look alike.
- A percentage of three things is not a percentage: write "2 of 3".
- A failed load says so. It is not an empty list and it is not a zero.
- A list cut short, a cut axis or a ranking says so beside it, and "Other" says what it holds.
- When a count and a rate move in opposite directions, say why and what the rate is divided by. Round once, from the raw numbers.
- When two sources do not agree, show both and say it. Never adjust one to fit.
- If the way of measuring changed, mark the date and do not compare across it.
- When people act on the slow or bad cases, show those, not only the average.
- "After the change" is a fact. "Because of the change" needs proof.
- "Skipped", "never reached" and "not applicable" are different answers. Compared items get the same checks, in the same order.
- A value corrected in one place changes in every place that shows it.
- A total counts everything, not the page on view. "Recent" is recent and "live" is live: change a value and see if it moves.
- Every important figure can be traced to its source, its unit and its dates. If you cannot trace it, ask before calling it false (T7).
- An estimate is called an estimate.
- Say when it was updated if it can be old.
- An hour shared by people in different places carries its zone: "17:00, Madrid time".
- A record of changes says the old value, the new one, who and when, and the reason if there is one.

## One format (D5)

A format given in the brief wins over the one of the language: if they write 18 €, write 18 €.

Decide once, format in one function and use it everywhere: lists, detail, totals, exports and messages.

| | English | Spanish |
| --- | --- | --- |
| Date | 9 Mar 2027, or Mar 9, 2027: whichever the product already uses | 4 ene 2027 |
| Money | €2,000.00 | 2.000,00 € |
| Time | 17:00, or 5:00 PM: whichever the product already uses | 17:00 |

Not in one column: "Mar 9", "11-03-27", "2027.03.12" and "next Tuesday"; nor "€312.40", "EUR 89" and "€2k". A short form such as "2k" is for a chart axis, not beside exact amounts. A relative date ("today") is fine when the whole column follows the same rule for it. Machine formats (ISO) stay in code and files.

## Tables

- Text on the left, numbers on the right with tabular figures, headers aligned like their column.
- Headers in sentence case. A hairline or space between rows. No stripes, no filled header band by default.
- Columns as wide as their content needs. The name gets the free width, and on a very wide screen the table stops growing before the action ends up far from the value it changes.
- A date, an amount or a state stays on one line. If something has to use two, it is the name.
- A form that adds rows to a table lines its fields up with the columns.
- Header, row under the pointer, selected row and keyboard focus can be told apart.
- The first column stays when it scrolls sideways, and the scroll is visible.
- In a long table or board, the column names stay in view on the way down.
- One action per row in view, the rest in a menu. Actions for many rows appear when rows are selected.
- Sorting and filters show their state and keep it after a reload.
- For a short list, show it all instead of paginating.

## Charts

First ask if a number, a sentence or a short sorted table answers better.

| Question | Form |
| --- | --- |
| Is it going up? | Line, or columns if there are few periods |
| Which is bigger? | Sorted horizontal bars |
| What part? | One stacked bar, five parts at most |
| How far from the goal? | Bar with a mark at the goal |
| Why did the total change? | Steps from the old total to the new one, one per cause |
| Before and after, for several things | Two dots on one scale, joined by a line |
| Where? | A map only if the place matters; if not, sorted bars |

- One mark for each person or thing works when there are few of them, or when each has its own place or hour. With dozens in every group they turn into a stain, and nobody can compare two: use a length, or a box that fills up to its limit.
- A figure touches its own mark and stays clearly further from the next one. If a reader could give it to the neighbour, move it.
- **The chart does not dress up as its subject.** A pool drawn as lanes full of dots hid its answer behind the idea; plain bars with the answer in the title worked (`examples/chart-with.html`). Make the plain version first, look at both from far away and at phone size, and keep the one that answers sooner. Put the character in the title, the type and the colour.
- One series by default. For another measure, a control changes it.
- One hue for the subject, greys for the context. No colour per bar.
- A smooth line, drawn with a monotone cubic (d3's `curveMonotoneX`, `type="monotone"` in Recharts). It passes through every value, never goes above or below the two it joins and is flat between equal ones. A spline with tension, or a plain Catmull-Rom, invents a hump between two equal days: do not use it.
- No dot on every value. Show the point and its figure on hover, focus and touch. With six values or fewer, or on paper and slides, the points and figures may stay in view.
- Square corners on bars, and bars start at zero. A line may start higher if the axis says so: "from 94%".
- Never two vertical scales on one chart: any two lines can be made to cross. Use two small charts, with one shared scale if people compare them.
- A point with no neighbours needs a visible mark, or it vanishes. A gap in the data is a gap in the line.
- A scale people can read: 3 to 5 faint lines with round values.
- Direct labels before a legend. With one series, no legend.
- Mark the event that explains a jump, in words.
- What has not happened yet is drawn differently from what has.
- A chart without data keeps its frame and says when there will be some.
- Never move a point to make room for its label: move the label.
- A circle sized by a value grows by area, not by width.
- Hours, weekdays and stages keep their own order. Distances in time are in proportion, or it says they are not.
- An estimated point looks different from a measured one.
- Lines, points and edges that carry meaning have 3:1 contrast. A colour scale says which end is more.
- Say the finding in one sentence, on the chart or beside it. The same sentence, or a table, serves whoever cannot see it.
- Draw it for the size at which it will be seen. If it is exported, open the file where it will be used.
- A live chart can be paused.

## Maps

Shade areas by a rate, never by a total: the large areas would always win. Totals are circles. One hue from light to dark, no rainbow. Pins that overlap join into one with its count. Keep the map's credits visible, and give the same places as a list that follows the filters.

## Diagrams

A diagram shows how things connect; a screenshot shows what people see. If a list or a table says it, use that.

- **Nothing without evidence.** Every box, line and "inside of" comes from the code, a document or a person. What you could not confirm goes in a list beside it, not in the drawing. Say what was left out or joined.
- A flow already says how much with its width. Do not add a mark for each unit on top: it is the same fact twice, and the eye stops at the texture.
- Boxes carry the product's own words, not "AI engine".
- More than nine or so boxes: is it an overview plus a detail?
- One direction of reading. Lines do not cross, share a path or an end point, or pass behind a box they do not join. Every arrowhead can be seen, and every way out of a decision has its label.
- Leave out an arrow when the order already says it. The key explains each kind of line used, and nothing else.
- Different things look different. An icon in a box is fine if it tells its kind, such as a database or a person.
- Labels are horizontal and do not touch the lines. One accent, for the point of the diagram. No glow.
- Before and after: what did not change stays in the same place, and each change is named.
- If sizes mean something, they are in true proportion.
- On a phone a wide diagram scrolls in its own box, with its text readable.
- What a tool lays out by itself is a draft. Animate only to explain an order (M1).
