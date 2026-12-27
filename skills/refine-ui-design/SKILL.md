---
name: refine-ui-design
description: Apply a bounded 14-point typography, spacing, copy and hero composition polish pass to an existing web UI or draft. Use when explicitly requesting the 14-rule refinement or needing a targeted visual-hierarchy cleanup without a full redesign; not a broad anti-slop, art-direction, typography-specification or UX audit workflow.
---

# Refine UI Design

Make interfaces feel deliberately designed rather than generated. Preserve the user's branding, task flow, requested content, accessibility, and functionality. Improve the existing design system before introducing another one.

Use this as the narrowly scoped visual finishing pass, not an additional mandatory stage. For comprehensive generic-UI remediation or visual direction, select anti-slop or the appropriate primary taste procedure instead; use typography-and-layout for formal type specifications and design-system-engineering for component-system architecture. Do not select overlapping reviews solely to repeat their guidance. Agentit's task-router determines BUILDER/REVIEW depth and no other skills activate automatically.

Source: original actionable synthesis of general design techniques demonstrated in a user-supplied silent UI refinement clip; no upstream skill, software, video frames or third-party assets are vendored.

## Workflow

1. Inspect the existing design, brief, target audience, viewport sizes and brand constraints. If implementing, inspect shared styles, tokens and relevant components. Identify the visual hierarchy and the primary user action.
2. Apply the 14 refinements below in order. Treat measurements as starting points, not universal accessibility rules. Implement shared tokens and reusable component styles instead of isolated arbitrary changes.
3. Render the result at representative mobile and desktop widths. Compare before/after when possible. Check hierarchy, spacing, text wrapping, contrast, imagery and functioning controls. Iterate until the interface looks coherent.
4. For an audit, prioritize concrete findings by impact, identify affected elements, propose actionable fixes and show how to verify them. For implementation, make the changes rather than merely listing suggestions.

## The 14 refinements

### Typography and hierarchy

1. **Use a restrained type scale.** Introduce a small set of consistent sizes for display headings, section headings, component titles, body text and small text. Reuse semantic tokens; avoid arbitrary near-duplicate sizes.
2. **Keep card titles below section headings.** Make the visual hierarchy obvious: page/hero title > section title > card title > supporting text. Preserve meaningful semantic heading structure.
3. **Default to regular or medium weights.** Start with 400 for body and 400–500 for headings. Use heavier weights only for meaningful emphasis, legibility or an established brand.
4. **Prefer upright headings.** Remove ornamental italic fragments from headings. Retain italics when semantic emphasis or a deliberate brand/editorial choice requires them.
5. **Fine-tune text inside cards.** As a starting point, size supporting card text 1px smaller than comparable text outside the card, if comfortably readable. Do not reduce already small or essential text.
6. **Fine-tune button labels.** As a starting point, size button text 1px smaller than adjacent body text while preserving legibility and adequate touch targets. Do not shrink controls for aesthetics.
7. **Tighten tracking at larger sizes.** Gradually reduce heading letter spacing as font size increases; judge against the actual typeface. Avoid cramped body text or tracking that impairs reading.
8. **Tighten large-heading line height.** Start around 1.05–1.2 for display text and 1.4–1.6 for prose, then adjust for glyphs, accents, language and responsive widths. Never clip text.

### Layout and content

9. **Give major sections breathing room.** Use a consistent spacing scale; group related elements tightly and increase gaps between distinct sections. Adapt vertical rhythm to the information density, particularly on dashboards.
10. **Balance wrapped headings.** Avoid isolated final words and lopsided line lengths. Use suitable text widths and, where supported, `text-wrap: balance`. Avoid hard-coded line breaks that fail on mobile or localization.
11. **Remove decorative labels and badges.** Cut redundant eyebrow labels, category badges, numbering, filler copy and decorative microtext. Retain useful status, trust evidence, navigation, accessible labels and necessary information.
12. **Limit font families.** Use one sans-serif family for body text and one consistent family for all headings (possibly the same family). Respect a deliberate established brand. Avoid mixing arbitrary typefaces.

### Imagery and hero composition

13. **Prefer high-quality, authentic photography.** Use relevant real photography or user-supplied assets when the subject benefits from realism. Choose correctly licensed images with natural light and plausible detail; avoid generic, over-saturated or artificial imagery. If real photography is unavailable and permitted, use realistic generated imagery without misrepresenting actual people, places or products. Avoid filler photos when a product screenshot, diagram or no image communicates better.
14. **Consider centered copy over full-bleed photography for immersive heroes.** For hospitality, travel, lifestyle and other image-led stories, try a full-width photo with a clear focal point and centered concise headline, supporting text and primary action. Ensure text and controls have sufficient contrast (scrim/gradient if needed), safe cropping and a responsive layout. This is a composition option, not a requirement for SaaS, dashboards, e-commerce or conversion-focused heroes; use split layouts, product visuals or text-first layouts when more effective.

## Implementation checks

- Use existing tokens, CSS variables and components; define a restrained type and spacing scale if none exists. Apply consistently to repeated elements and states.
- Preserve meaningful content, accessible names, keyboard navigation, focus visibility, fluid text sizing, usable target sizes, contrast, and user-specified brand/visual constraints. Never trade accessibility or function for smaller typography or fewer labels.
- Prefer fewer purposeful visual elements over repetitive card grids, unnecessary decoration and ornamental labels. Do not remove cards that organize necessary information.
- Check responsive desktop and mobile layouts, long headings, translations, zoom, hover/focus/disabled states and real interaction. Check image loading, crop, alt text and contrast.
- For marketing pages, confirm the first screen communicates what is offered, who it is for and the next step. For tools, prioritize task completion and information hierarchy.
- Treat the numerical suggestions as adjustable defaults and explain meaningful deviations if reporting the refinement.

Finish with a concise account of what materially improved and any unresolved limitations.
