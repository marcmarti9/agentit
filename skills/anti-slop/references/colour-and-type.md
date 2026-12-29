# Colour and type

Detail for S2, S4, S5, S8, S9 and Y1 to Y6.

## Where the palette comes from

In this order: the project's tokens, the brand, the product's own world (its material, its place, its objects). Not from what is in fashion, and not from the first colour that comes to mind: that one is the same for every model.

Two families are off by default, with all their neighbours:

- **violet**: purple, indigo, lilac, magenta, and the blue to violet gradient;
- **terracotta**: orange, rust, burnt sienna, clay, copper and amber as the accent, often on cream with a serif title. It became common as the cure for the first.

**Beige** is the background of that second habit: cream or sand paper, a thin serif title, a terracotta pill button and two figures under a hairline. Change the words and it sells tennis, a dentist or payroll. If it could be nine other businesses, it is nobody's. Take the colour from the place or the thing, and use enough of it to be noticed. On a brand page decide how much colour before which one: a bold page gives whole areas to one colour, about a third of what is seen or more, not a few touches over white.

Near-black with one neon colour and a glow is the third habit. Emerald is where a model goes when it is told "not violet", and white cards with grey borders and one blue accent is where it goes when it is told to be calm. Neither is wrong; both need a reason like any other.

Use one only if it suits this project especially well, and write why in one line: "the brand has been orange since 1998", "a saffron importer". "Warm", "modern", "creative" or "it is about clay" are not reasons: they would fit a hundred other products. A brand that really is violet stays violet. Leaving them out does not mean grey, or everyone's blue: look at the product for a colour. A pottery studio has its glazes, a port its buoys, a clinic the colour on its door. Warning and error colours keep their usual amber and red.

A brand's colours and fonts come from its files or its website, never from memory. If you cannot open them, ask.

Say the choice before painting: "accent: the green of the house glaze, #0f5c4c".

## Roles

One background, one raised surface, one hairline, three text tones, one accent, and semantic colours for error, warning and success. Every value comes from a token. A colour typed by hand in the middle of a file is the start of the drift.

- In a tool used all day, backgrounds are quiet so that states, photos and data are what stands out.
- Second-level text on a coloured surface is a shade of that colour, not the grey used on white: it looks dirty there and often fails contrast.
- White and near-black are fine. Tinting greys is a choice, not a duty.
- One grey family, warm or cool.
- A list where each row has an icon of one colour and a label of another, with a single urgent row, has one meaning and many colours. Grey the icons and labels; colour the urgent one (S4, S6).
- Count the places that use the accent. More than the main action, the selection and one figure is too many.
- A light, bright accent (yellow, lime, a pale tone) is a background with dark text on it, never the colour of the text. Links, small text and the focus ring take a darker version of it. On a block of colour, the button and the focus ring change too, so they can still be seen.
- Success, warning and error appear only with that meaning. A zero change is not green.
- Never by colour alone: add a word, a sign or a shape.
- With the system's high contrast on, borders, focus and states are still seen. With reduced transparency, glass becomes solid.
- Check pairs on the real background, including hover, disabled, selected and dark mode.
- In dark mode show depth with lighter surface steps, not with bigger shadows or a glow. The accent keeps its hue, a little lighter and softer. Apply the saved mode before the first paint so the page does not flash white, and never invert photos.
- Light or dark follows where and when people use it, or their system setting.

## Allowed gradients

A mask that fades content at a scroll edge, a skeleton shimmer, a scrim that keeps text readable over a photo, a pattern that means something in a chart, and any gradient the brand has reserved for a purpose. None of them is decoration.

A grid of lines behind a headline is decoration drawn with gradients: remove it (S2). A grid stays where it measures something, such as a chart, a plan or a drawing canvas.

## Sizes

A working scale for a product: 12, 14, 16, 20, 24, 32. For a landing page: 16, 20, 32 and one large size. Adjust to the typeface, then stop adding. If two neighbouring sizes are hard to tell apart, one of them is extra.

- Body: 14 to 16 in apps, 16 or more in pages to read. Inputs at 16 on phones, or iOS zooms in.
- Line height: 1.4 to 1.6 for text, 1.05 to 1.2 for large titles.
- Letter spacing: 0 for text, slightly tighter only above about 32px.
- Huge type is for a few words. A whole sentence goes one or two sizes smaller, so the first screen still holds the text and the button. Spacing never tighter than -0.04em.
- Light text on dark looks thinner: a little more line height and, in thin faces, one more step of weight.
- Weights: 400 and 500 or 600.
- `text-wrap: balance` on headings and `pretty` on paragraphs, so none ends on a single word. A number and its unit stay together with a non-breaking space: "10 MB", "1.250 €". No break typed by hand.

## Families

Keep the project's font. If there is none, choose one on purpose (Y4): the face a framework brings by default, and the icon set that comes with it, are in every other product too. Write the reason in one line, such as "round and heavy, because the classes are for children". For a tool used all day the system font is a sound answer, as long as someone chose it. Test it with this product's real words, figures and accents. One family is normal. A second one needs a job, such as large titles. Monospace may be that second one, or the only one, if it suits the product.

Know what the font cannot do. A title font with thin strokes breaks when it is small: set its smallest size and use the text font below it. Load the real weight, because a bold the browser imitates looks swollen. Check that it has every sign you use (€, ñ, arrows) and figures of equal width; many do not. Check too that the page really loaded it and is not showing the fallback. A decorative or handwritten face never carries prices, figures or legal text.

## Other scripts

In Arabic, Persian, Urdu or Hebrew: `dir="rtl"` and `lang` on the page, logical properties (`margin-inline-start`, `text-align: start`), the whole layout mirrored, and only the icons that show direction turned round. Isolate Latin words and signed numbers with `<bdi>`, or "+12%" reads "12%+". Arabic takes no letter spacing and needs more line height, 1.6 to 1.8. Progress bars and sliders fill from the right; play buttons, clocks, ticks and logos are not turned. Fields for email, addresses and codes stay left to right. One kind of digits per screen. Hebrew titles need a line height of 1.15 to 1.25, and its buttons use the noun or the infinitive, which address everyone. Quoted scripture or poetry is copied from a checked source and never decorated.

In Chinese, Japanese or Korean: the right `lang`, a family drawn for that script, body line height of 1.5 to 1.7, small labels of 12px or more and `word-break: keep-all` in Korean. In none of these scripts use a slanted imitation of italics, or a Latin font that leaves the rest to chance.

## Figures

`font-variant-numeric: tabular-nums` where numbers form a column or change in place. Formats are D5, in [data.md](data.md).

## Icons

Use the set the project has. One size per context, the colour of the text next to it, and one stroke width that goes with the weight of the font: thin icons beside heavy letters look borrowed. If the font changes, the icons change with it. Its shape means what it does: a bin deletes, it does not archive. An icon alone needs a name for assistive technology and usually a visible label. Keep the ones that help to recognise something at a glance: an envelope before an address, a phone before a number, the symbol of each section in a menu. There the icon can replace the word, not the other way round. Before removing any, look at the screen without it: if it gets plainer or slower to read, it stays.

A tinted square with an icon on top of each card is the most repeated ornament there is. Remove the square first, then see whether the icon is still needed.

For a real company use its real logo, with its own proportions, or write its name. In a grid of services everyone recognises, the logo alone is quicker than nine rows of names; the name stays for assistive technology and on hover or focus. Beside a logo few people know, write the name. A service already connected still shows it. When the product's own logo carries a gradient or a glow, keep the name and the shape and offer a flat version. Never rename the product, and never replace its logo without a yes.

## Radius

State the scale in one line, such as "controls 8, cards 12, switches full". Inside a rounded box, inner radius = outer radius - padding: a 20px card with 8px of padding holds a 12px photo and 12px buttons. It applies to what sits in the corner; when the padding is as large as the radius the corners do not meet, and the inner one keeps the scale's value. Not everything is a pill.
