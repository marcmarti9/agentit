# Anti-slop: coverage of the merged sources

Date: 2026-12-25. Skill: `skills/anti-slop`. One row for each rule, or tight group of rules, in each source. The ids are those of `SKILL.md`; file names are in its `references/`; "decision N" is a row of `references/decisions.md`.

- 14 sources, 301 rows. 288 are in the skill, either kept or settled in the decisions table. 13 are left out with the reason.
- They become 59 rules. 25 contradictions are resolved.
- Rules written for this skill, with no direct source: D4, M2.
- `unslop` and `stop-slop` are retired in the same change, by decision of the owner. What they had and this skill does not is marked below.

### Video part 1

Ten rules shown on screen. Ideas only.

| Source rule | Where it is | Note |
| --- | --- | --- |
| No coloured left borders | S1 |  |
| Delete the extra text | T1 |  |
| Never nest modals | B3 |  |
| Write plain copy | T3 |  |
| Critique it, then delete more | step 6 |  |
| Badges are for exceptions | S6 |  |
| No layout shift | L5 |  |
| Make the full row clickable | B1 |  |
| Study real apps | P2 |  |
| Use one skeleton | B4 |  |

### Video part 2

Ten rules shown on screen. Ideas only.

| Source rule | Where it is | Note |
| --- | --- | --- |
| No glows or gradients | S2 |  |
| Emoji are not icons | S5 |  |
| No fake live dots | S7 |  |
| No eyebrow labels | T5 |  |
| Fix your scrollbar | S10 |  |
| Buttons name the action | T4 |  |
| Use fewer font sizes | Y1 |  |
| Avoid unusual characters | T10, T6 |  |
| Do not invent numbers | T7 |  |
| Reuse components | B5 |  |

### Video part 3

Added 2026-12-27, after the figures above. Ideas only; the skill then has 62 rules.

| Source rule | Where it is | Note |
| --- | --- | --- |
| Do not draw your photos | S11 | New |
| Dates and numbers one way | D5 | New |
| Colour only for meaning | S4, S6 | Sharpened |
| Highlight rows on hover | B1 | Sharpened |
| One primary button | B2 | Sharpened |
| Delete AI words | T3, text.md | Sharpened |
| Fewer borders | S3 | Sharpened |
| Same width on every page | L9 | New |
| Align exactly | L3 | Sharpened |

### deslop-ui (gwevans/skills)

MIT since 26 December 2026; it had no licence when first read. Read again whole on 28 December 2026.

| Source rule | Where it is | Note |
| --- | --- | --- |
| Project rules win | Who decides |  |
| Delete text that is not actionable | T1 |  |
| One term per concept | T3 |  |
| Long help in a tooltip | T1 |  |
| Each fact once | T2 |  |
| One label per input | T1, interface.md |  |
| Literal copy and exact buttons | T3, T4 |  |
| No eyebrows, numbering or capitals | T5 |  |
| No separators | T6 |  |
| Fewest borders, never nested | S3 |  |
| No left border | S1 |  |
| Badges for exceptions | S6 |  |
| Colour for meaning | S4 |  |
| No glow, gradient or pulse | S2, S5, S7 |  |
| Hide what does not apply; keep the upsell visible | B7 |  |
| Useful empty state | T11, B6 |  |
| Related things together, control next to its effect | L2 |  |
| Main content above the fold, one dominant thing | L1 |  |
| Shared container; use the width before truncating | L4, layout.md |  |
| Padding on the parent, one alignment, equal siblings | L3, layout.md |  |
| No shift and no weight change on select | L5 |  |
| Whole row clickable | B1 |  |
| Summary first | B7 |  |
| One skeleton | B4 |  |
| One primary button | B2 |  |
| No nested modals | B3 |  |
| Tabs in the URL | B8 |  |
| Reuse; simple is not bland | B5, L7 |  |
| Real logos | S5 |  |
| Monospace only for machine text | None | Removed by Marc on 28 December 2026 |
| Straight charts, visible isolated points | D3 |  |
| Three options for a large redesign | Order of work |  |
| Critique, delete again, clean dead code | step 6, P3 |  |
| Never flash an empty state while loading | B4, interface.md | Added 28 December |
| Cap long lists with "Show more" | B7, interface.md | Added 28 December |
| Offers may use colour and repeat their button | B7, interface.md | Added 28 December, with limits set by the owner |
| An empty state says what the user gets | interface.md | Added 28 December |
| Sparkle icons | - | Left out by the owner |
| Straight chart lines and square marks | D3 | The owner prefers smooth lines |
| No extra max width on text | - | Not taken: Y6 asks for 45 to 75 characters |
| Design tools and research connectors | - | Not taken: the skill does not depend on installed tools |

### unslop

CC BY 4.0. Signs, passes, tokens and visuals.

| Source rule | Where it is | Note |
| --- | --- | --- |
| Purple to blue gradients | S2, S4 |  |
| Gradient text | S2 |  |
| Coloured glows and drop shadows | S2 |  |
| Radial washes and blurred blobs | S2 |  |
| Neon borders | S3, colour-and-type.md |  |
| Many near-identical tints for text | colour-and-type.md |  |
| Everything highlighted | S4 |  |
| Glass cards | S2 |  |
| Headings at 800 or 900 | Y2 |  |
| Tracked capitals | T5 |  |
| Too many sizes and weights | Y1, Y2 |  |
| Mixed number formats | Y5 |  |
| Negative spacing on small text | colour-and-type.md |  |
| Italics for emphasis | Y3 |  |
| Emoji as icons or in pills | S5 |  |
| Icons of many sizes, nudged icons | S5, L3 |  |
| Arbitrary spacing values | L2, layout.md |  |
| Rows of different height, uneven padding | L3 |  |
| Groups closer to neighbours than to their items | L2 |  |
| Empty above and cramped below | layout.md |  |
| Greeting headlines | T8 |  |
| Exclamation marks | T8 |  |
| Changes without a reference | T12 |  |
| Wordy placeholders | T1 |  |
| Hype words | T3 |  |
| Full stops on labels | text.md |  |
| Fake-looking data | T7 |  |
| Glowing pills, PRO and New badges | S6 |  |
| Everything a full pill | S8 |  |
| Rainbow or glowing charts | D3 |  |
| Every series in shades of the accent | D3, S4 |  |
| Sparklines on every card | D2 |  |
| Equal cards with the same chart | L6, D1 |  |
| Gradient or orb logos: keep name and shape, offer a flat one | S2, colour-and-type.md |  |
| Do not swap a decoration for another fashion | layout.md |  |
| Depth in dark mode by surface steps | colour-and-type.md |  |
| Only a URL or a screenshot: rebuild the original first | layout.md |  |
| Pill above the headline | T5 |  |
| A headline for any product | T3, L7 |  |
| Floating blobs, orbs and grids | S2 |  |
| Everything centred | L6 |  |
| Three or more buttons | B2 |  |
| Unsourced proof: ask if it is real first | T7, text.md |  |
| Parallax and floating elements | M4 |  |
| Emoji feature cards | L6, S5 |  |
| Glossy 3D blobs, robots, brains | layout.md |  |
| Text, buttons or logos baked into images | layout.md |  |
| Image edges that do not blend | decision 18 | Left to the project's art direction |
| A visual on every section | decision 17 |  |
| Pulse on static things | S7 |  |
| transition-all and hover scale | M3, M4 |  |
| Springs on simple UI | M4 |  |
| Everything flying in | M4 |  |
| Animating size and position | M3 |  |
| Template look: grey page, one accent, no world | L7 |  |
| Direction found in the product itself | L7, layout.md |  |
| Nine ordered passes | Order of work | Reduced to six steps |
| Token scales and radius arithmetic | S8, colour-and-type.md, layout.md |  |
| Before and after with the same state | step 6, P4 |  |
| Glyph, engraving and grain effects | not included | Art direction, not cleaning. Goes away with the retired package |
| Image prompts | not included | Image generation is another skill |
| Story video and snapshot scripts | not included | Production tooling. Goes away with the retired package |

### stop-slop

MIT. Eight rules, phrase lists and structures.

| Source rule | Where it is | Note |
| --- | --- | --- |
| Cut filler phrases and openers | T9, text.md |  |
| Kill all adverbs | decision 23 | Weak sign only |
| Binary contrasts and negative listings | T9 |  |
| Dramatic fragments and rhetorical setups | T9, text.md |  |
| Active voice, a person as subject | text.md, decision 23 |  |
| No false agency | text.md |  |
| Be specific, no lazy extremes | T3, text.md |  |
| Put the reader in the room | T3 | Applied as "the user's words" |
| Vary rhythm, two beats three | T9, text.md |  |
| No em dash | T10 |  |
| Trust the reader | T1, text.md |  |
| Cut quotables | T9 |  |
| Business jargon | T3, text.md |  |
| Meta commentary | text.md |  |
| Vague declaratives | text.md |  |
| No sentence starts with a Wh- word | decision 23 | Rejected as a rule |
| Five-dimension score | not included | A number adds no action. The yes/no check replaces it |

### humanizer

MIT. Twenty-six patterns and the limits.

| Source rule | Where it is | Note |
| --- | --- | --- |
| 1 Not X but Y | T9 |  |
| 2 One-line closers | T9 |  |
| 3 Sayings that sound deep | text.md |  |
| 4 Staged run-up | T9 |  |
| 5 Arguing with no one | text.md |  |
| 6 Forced triads | T9 |  |
| 7 Repeated openings | text.md |  |
| 8 Dashes as connector | T10 |  |
| 9 Stacked qualifiers | text.md |  |
| 10 Hyphenated pairs everywhere | not included | Too weak alone, and hyphens are often correct |
| 11 Passive and missing subjects | decision 23 |  |
| 12 Overused AI words | text.md |  |
| 13 Inflated significance | text.md |  |
| 14 Vague connection | text.md |  |
| 15 Shallow -ing riders | text.md |  |
| 16 Sales language | T3 |  |
| 17 Borrowed authority | T7, text.md |  |
| 18 Avoiding is, are and has | text.md |  |
| 19 Bold as decoration | text.md |  |
| 20 Decorative headings | T5, text.md |  |
| 21 Curly quotation marks | T10, decision 1 |  |
| 22 Chatbot residue | text.md |  |
| 23 Knowledge disclaimers and guesses | text.md |  |
| 24 A heading repeated in the first sentence | T2, text.md |  |
| 25 Writing about the document | text.md |  |
| 26 Re-explaining what the reader knows | text.md |  |
| Preserve facts, voice sample beats the list | text.md |  |
| When not to act | text.md |  |

### hallmark

MIT. Named anti-patterns, gates that add something, copy and small motion.

| Source rule | Where it is | Note |
| --- | --- | --- |
| Purple hero, gradient headline, aurora, orbs | S2, S4 |  |
| Inter everywhere | decision 12 |  |
| Three-column feature grid, icon-tile card | L6 |  |
| Card in card | S3 |  |
| Side-stripe card | S1 |  |
| Full-height centred hero | L6, decision 13 |  |
| Pure black and white | decision 9 |  |
| Italic headers | Y3 |  |
| Eyebrow on every section, tag beside the title | T5 |  |
| Shadow glow on dark | S2 |  |
| Glass without purpose | S2 |  |
| Hover-only affordances | B8 |  |
| Numbers without tabular figures | Y5 |  |
| Animate on scroll everywhere | M4 |  |
| Mismatched icon sets, emoji icons | S5 |  |
| AI illustration look | layout.md |  |
| Invented metrics | T7 |  |
| Redrawn browser, phone or terminal | layout.md |  |
| Improvised tokens | interface.md, colour-and-type.md |  |
| Clickable text in two lines | interface.md |  |
| Lottie or 3D for a still object | layout.md |  |
| Sound on autoplay, no poster | layout.md |  |
| Lazy-loaded main image | layout.md |  |
| transition-all | M3 |  |
| Hover scale, several hover effects at once | M4, interface.md |  |
| Bouncy easing | M4 |  |
| Moving gradients, cursor followers | motion.md |  |
| Carousels that move alone | motion.md |  |
| Celebratory success toasts | decision 15, M6 |  |
| Confirming reversible actions | B3, decision 14 |  |
| Tooltip delays | motion.md |  |
| Animated focus ring | M5 |  |
| Toasts that shift the page | interface.md |  |
| Spinners that flash | interface.md |  |
| Straight quotes, double hyphens, three dots | decision 1 |  |
| Placeholder names and startup clichés | T7 |  |
| z-index 9999 | interface.md |  |
| Every section with the same padding | layout.md |  |
| 100vw widths, minmax tracks | layout.md |  |
| Accent over 5% of the view | colour-and-type.md |  |
| Spacing off the scale | L2 |  |
| Measure of 45 to 75 characters | Y6 |  |
| All interactive states | B6 |  |
| Reduced motion for every animation | M5 |  |
| Decorative elements hidden from assistive technology | interface.md |  |
| Sideways scroll from 320 | L8 |  |
| Bars centred vertically | L3 |  |
| Families and outlier face | Y4 |  |
| Inputs keep border and height | interface.md |  |
| Contrast thresholds | S9 |  |
| Generic header and footer | layout.md |  |
| Hero fits the first screen | L1, layout.md |  |
| Decoration without purpose | S2, D1 |  |
| Long-word wrap and tight capitals | layout.md |  |
| Second sticky bar | layout.md |  |
| Radio tabs that jump the scroll | B8, L5 |  |
| Six-axis critique | Final check | Philosophy, hierarchy, execution, specificity and restraint became questions |
| Specimen fall-through, repeated structure, variety gates, stamps, log | not included | Needed by a page generator. Inside one product consistency wins (decision 21) |
| Theme and studied-DNA gates | not included | Only make sense with hallmark's own themes |

### design-taste-frontend

MIT. House rules, laws, app screens, tables, charts and copy.

| Source rule | Where it is | Note |
| --- | --- | --- |
| Page or app screen are different jobs | layout.md |  |
| Idea from the subject | L7, layout.md |  |
| Headlines in two lines at every width | Y6, decision 19 |  |
| First screen answers the first question | L1, layout.md |  |
| Complete content | layout.md |  |
| No icon feature cards, pill badges or ornaments | L6, T5, S6 |  |
| One pair of outer margins | L3, layout.md |  |
| Real imagery first, no fake screenshots | layout.md |  |
| App screens: question, answer, next action | L1, layout.md |  |
| Tables: alignment, header, sticky column, bulk actions | data.md |  |
| Charts: form by question, one hue, straight | D3, data.md |  |
| Real links, focus, alt text | B6, S9 |  |
| Look at three widths, critique and fix | step 6 |  |
| Keep the stack, content and what works | Who decides, P4 |  |
| A review stops before editing | Review job |  |
| Effect by risk order | Order of work |  |
| Feedback on every control | B6 |  |
| Dealt directions and palettes | not included | A method to invent a look, not to remove slop |
| Scroll scenes, entrance per section, moving picture | decision 8 | A quota of motion contradicts M1 |
| Image quota | decision 17 |  |

### image-to-code

MIT. Sections 14 to 17 and 29.

| Source rule | Where it is | Note |
| --- | --- | --- |
| Clean first view and short headline | L1, Y6 |  |
| First view works on small laptops | L1, L8 |  |
| No nested boxes | S3 |  |
| Less micro-interface clutter | S6, D1 |  |
| Layout, visual, type, content and density slop | L6, S2, Y1, T3, L2 |  |
| Image-first workflow and extraction rules | not included | A production method for another task |

### impeccable

Apache-2.0. Craft floor and modes.

| Source rule | Where it is | Note |
| --- | --- | --- |
| The brief wins | Who decides |  |
| Refinement preserves, redesign replaces | P4, Order of work |  |
| Judge by the job: persuade, operate, read, experience | layout.md |  |
| Look at the rendered result | step 6 |  |
| Loaded symbols are not decoration | layout.md |  |
| Existing design is evidence | step 1 |  |
| Finish browser surfaces | S10 |  |
| Contrast, focus, states, real content | S9, B6 |  |
| Named signs, warm paper palette among them | S4, decision 10 |  |
| Commands, binary and live mode | not included | Its own tool. Stays in the source package |

### ui-ux-pro-max

MIT. Rules for professional UI.

| Source rule | Where it is | Note |
| --- | --- | --- |
| No emoji icons, one icon family, one stroke | S5 |  |
| Official logos | S5 |  |
| Stable pressed and hover states | L5, B6 |  |
| Touch targets of 44px and spacing | L8, mobile.md |  |
| Contrast in both themes | S9 |  |
| Semantic tokens | colour-and-type.md |  |
| Safe areas and fixed bars | mobile.md |  |
| Spacing scale and readable measure | L2, Y6 |  |
| Reduced motion and timings | M3, M5 |  |
| Search database, dials and design system generator | not included | A catalogue, still useful on its own |

### appllama-app-design-skill

MIT. Nine anti-slop laws and the motion laws.

| Source rule | Where it is | Note |
| --- | --- | --- |
| No default AI styling | S2, S4 |  |
| One accent on every screen | S4 |  |
| One radius scale | S8 |  |
| Icons from one set, emoji only in content | S5 |  |
| One label per intent | T4 |  |
| Emphasis inside the family | Y3 |  |
| Full state cycles | B6, B4 |  |
| Mechanical count before finishing | antislop.py |  |
| Native controls, semantic colours, both themes | mobile.md, S9 |  |
| How often it is seen decides the motion | motion.md |  |
| Interruptible, real gestures | motion.md, mobile.md |  |
| Real content, no lorem | T7 |  |
| React Native engineering, navigation API and performance | not included | Implementation knowledge for one platform |

### diagram-design

MIT. Universal anti-patterns.

| Source rule | Where it is | Note |
| --- | --- | --- |
| Dark with cyan or purple glow | S2 |  |
| Monospace as the technical font | None | Removed by Marc on 28 December 2026 |
| Identical boxes for every node | data.md |  |
| Legend over the drawing | data.md |  |
| Labels crossed by lines | data.md |  |
| Vertical text | data.md |  |
| Three equal summary cards | L6 |  |
| Shadows on nodes, large radius | S3, S8 |  |
| Accent on every important node | S4 |  |
| Copying an automatic layout | data.md |  |
| Connector geometry rules and diagram types | not included | Specialised drawing knowledge |

### Decisions taken with the owner

Generalised, without naming any product.

| Source rule | Where it is | Note |
| --- | --- | --- |
| No italics | Y3 |  |
| No beige by default | S4, decision 10 |  |
| No text that reassures | T1 |  |
| Nothing cut off | L4 |  |
| Whole rows open, disabled controls do not | B1 |  |
| Each animation shows what happens | M1 |  |
| Simplifying keeps every function, with a list of what moved | P4 |  |
| A project rule can reserve a gradient | Who decides, P1 |  |
| Reserved scrollbar space must not cut the header | interface.md |  |
| Locked options stay visible after the available ones | B7, decision 24 |  |
| Native Spanish wording | text.md |  |
| Actions are buttons or rows, not underlined text; underline stays for documents and links in a sentence | B9, interface.md | Decision of the user |
