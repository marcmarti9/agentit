# Colour and type

Detail for S2, S4, S5, S8, S9 and Y1 to Y6.

## Where the palette comes from

In this order: the project's tokens, the brand, the product's own world (its material, its place, its objects). Not from what is in fashion, and not from the first colour that comes to mind: that one is the same for every model.

Two families are off by default, with all their neighbours:

- **violet**: purple, indigo, lilac, magenta, and the blue to violet gradient;
- **terracotta**: orange, rust, burnt sienna, clay, copper and amber as the accent, often on cream with a serif title. It became common as the cure for the first.

Near-black with one neon colour and a glow is the third habit.

Use one only if it suits this project especially well, and write why in one line: "the brand has been orange since 1998", "a saffron importer". "Warm", "modern", "creative" or "it is about clay" are not reasons: they would fit a hundred other products. A brand that really is violet stays violet. Leaving them out does not mean grey, or everyone's blue: look at the product for a colour. A pottery studio has its glazes, a port its buoys, a clinic the colour on its door. Warning and error colours keep their usual amber and red.

Say the choice before painting: "accent: the green of the house glaze, #0f5c4c".

## Roles

One background, one raised surface, one hairline, three text tones, one accent, and semantic colours for error, warning and success. Every value comes from a token. A colour typed by hand in the middle of a file is the start of the drift.

- In a tool used all day, backgrounds are quiet so that states, photos and data are what stands out.
- White and near-black are fine. Tinting greys is a choice, not a duty.
- One grey family, warm or cool.
- A list where each row has an icon of one colour and a label of another, with a single urgent row, has one meaning and many colours. Grey the icons and labels; colour the urgent one (S4, S6).
- Count the places that use the accent. More than the main action, the selection and one figure is too many.
- Success, warning and error appear only with that meaning. A zero change is not green.
- Never by colour alone: add a word, a sign or a shape.
- Check pairs on the real background, including hover, disabled, selected and dark mode.
- In dark mode show depth with lighter surface steps, not with bigger shadows or a glow.
- Light or dark follows where and when people use it, or their system setting.

## Allowed gradients

A mask that fades content at a scroll edge, a skeleton shimmer, a scrim that keeps text readable over a photo, a pattern that means something in a chart, and any gradient the brand has reserved for a purpose. None of them is decoration.

A grid of lines behind a headline is decoration drawn with gradients: remove it (S2). A grid stays where it measures something, such as a chart, a plan or a drawing canvas.

## Sizes

A working scale for a product: 12, 14, 16, 20, 24, 32. For a landing page: 16, 20, 32 and one large size. Adjust to the typeface, then stop adding. If two neighbouring sizes are hard to tell apart, one of them is extra.

- Body: 14 to 16 in apps, 16 or more in pages to read. Inputs at 16 on phones, or iOS zooms in.
- Line height: 1.4 to 1.6 for text, 1.05 to 1.2 for large titles.
- Letter spacing: 0 for text, slightly tighter only above about 32px.
- Weights: 400 and 500 or 600.
- `text-wrap: balance` on headings. No break typed by hand.

## Families

Keep the project's font. If there is none, the system font is a sound choice for a tool. One family is normal. A second one needs a job, such as large titles. Monospace may be that second one, or the only one, if it suits the product.

## Figures

`font-variant-numeric: tabular-nums` where numbers form a column or change in place. Formats are D5, in [data.md](data.md).

## Icons

Use the set the project has. One size per context, one stroke width, the colour of the text next to it. An icon alone needs a name for assistive technology and usually a visible label. Keep the ones that help to recognise something at a glance: an envelope before an address, a phone before a number, the symbol of each section in a menu. There the icon can replace the word, not the other way round. Before removing any, look at the screen without it: if it gets plainer or slower to read, it stays.

A tinted square with an icon on top of each card is the most repeated ornament there is. Remove the square first, then see whether the icon is still needed.

For a real company use its real logo, with its own proportions, or write its name. When the product's own logo carries a gradient or a glow, keep the name and the shape and offer a flat version. Never rename the product, and never replace its logo without a yes.

## Radius

State the scale in one line, such as "controls 8, cards 12, switches full". Inside a rounded box, inner radius = outer radius - padding: a 20px card with 8px of padding holds a 12px photo and 12px buttons. It applies to what sits in the corner; when the padding is as large as the radius the corners do not meet, and the inner one keeps the scale's value. Not everything is a pill.
