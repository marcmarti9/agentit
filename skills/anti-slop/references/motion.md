# Motion

Detail for M1 to M6 and S7.

## Should it move at all

Ask in this order and stop at the first no.

1. **What does it show?** Say it in one sentence with the objects on screen: "the page slides into the folder it was saved in". "It makes it feel alive" is not an answer.
2. **How often will the same person see it?** A hundred times a day: nothing, or the platform's default. Several times a day: under 150ms. Rarely: it may take its time.
3. **Is it true at that moment?** Only after the server has answered. If the interface updates first and the request fails later, undo it in view and say why.
4. **Is this a serious moment?** Paying, cancelling, deleting, signing in, losing work: state the result plainly.

Useful purposes: where something went, what changed, that a press was received, that work is running, how a thing works. When none applies, cut directly.

## Motion that tells the action

A generic tick or confetti says only "done". Use the object itself:

| Action | Shows |
| --- | --- |
| Archive a job | The row folds and goes towards Archive, and the count there goes up |
| Connect two services | The line between them closes |
| Upload a file | The file fills as the bytes arrive |
| Turn on a schedule | The clock hand moves to the chosen hour |
| Copy a link | The word "Copy" becomes "Copied" |

Rules: one per screen, short, interruptible, never in front of the next step, and the final frame is the real state. Text next to it still says the result.

## Values

| Use | Time |
| --- | --- |
| Press | 80 to 120ms |
| Hover, small change | 120 to 180ms |
| Menu, tooltip, dialog | 150 to 250ms |
| Depicting an action, rarely seen | up to about 600ms |

- Entering: ease-out, such as `cubic-bezier(.2, .8, .2, 1)`. Leaving takes about two thirds of the time.
- Springs only for things the finger drags.
- Animate `transform` and `opacity`. Colour is fine. Height, width, top and margin are not, unless the content really changes size and there is no other way.
- Write the properties: `transition: background-color .15s, color .15s`. Never `all`.
- Tooltips wait on hover and appear at once on focus.
- Nothing animates because it scrolled into view, except one authored moment on a page made to be watched.
- A picture fed by live data (a map with moving vans, a shoal with one fish per visitor) may move while the data is live (S7), slowly, with a pause button, and still under reduced motion. That is not the loop M4 forbids.
- Something that crosses a whole scene once, because the user chose it, may take up to 1.5 s. The controls answer at once and nobody has to wait for it.
- Content is there on arrival (M4). No section starts invisible and waits for a scroll observer: a fast scroll, a script that fails or a printed page would show a blank.
- An animation that explains how something works starts and ends on the complete picture, plays once, and can be paused, repeated and followed step by step.
- If scrolling drives a sequence on a brand page: one message at a time, words in view wherever people stop, no more than a screen per step, and plain stacked content on a phone.

## Remove on sight

Pulse, ping and breathing on static things. Cards that grow or rise on hover. Every block fading up. Floating shapes, parallax, cursor followers, moving gradients. Counters that run from zero. Shimmer on text. Carousels that move alone. Typing effects on text that is already there.

## Look at it slowly

Take a frame before it starts, at the beginning, in the middle, at the end and once it has settled, both opening and closing. Look for content that changes half way, a flash of the background when two things cross, a jump or a shadow that pops in at the end, and things already on screen that enter again. Interrupt it too: press twice quickly. On a page driven by scrolling, stop every half screen: no blank, no two sections at once, no heading under the bar. A capture of the whole page does not show this.

## Reduced motion

```css
@media (prefers-reduced-motion: reduce) {
  *, ::before, ::after { animation: none !important; transition: none !important; }
}
```

Then check that everything ends in its final state: elements that start at `opacity: 0` and wait for an animation would stay invisible. Loading must still be announced in words.
