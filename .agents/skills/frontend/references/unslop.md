# Unslop: audit, fixes and values

Read this when asked to polish, clean up or de-AI an existing screen, when planning a screen that no existing UI sets the style for, and when a tell from SKILL.md turns up and the fix is not obvious. The repo's own style and the request still win over anything here.

## Direction

For a screen with no existing style to match, and for a full pass, write five short lines before touching anything. Derive them from what the product does and who it is for, never from what is trending.

- **Product:** what it does and for whom, in one plain sentence.
- **Character:** two or three concrete words (`calm, exact, a little warm`). Clean, modern, sleek, minimal and premium are not allowed: they describe every template.
- **World:** the place or material the product belongs to (a note app near paper and ink, a monitoring tool near instruments and night shifts). It sets the tint of the neutrals, the accent and the visual.
- **Moments:** the one or two places where the screen gets rich color, material and detail, taken from what the product shows (a chart whose colors each mean a series, a rendered object inside the preview). Everything else stays quiet.
- **Signature:** one small detail only this product would have, used consistently (a live status dot, keycaps, a route line). One, not five.

A real brand (a logo file, a color or a typeface that is not itself a tell) is kept, and the direction is built around it.

## Audit and size the job

List every sign below that the screen shows, one line each with where it lives. Then size the job from the list:

- **Many signs across color, type, icons and copy:** a full pass, in the order spacing, color, icons, copy, type, layout, details, motion, each finished across the whole screen before the next. Spacing comes first because everything reads differently once the rhythm is right; copy comes before type and layout because the length of a headline decides its size and place.
- **A few:** fix only those. Keep the existing brand, palette, type and layout; bigger ideas go in the report as suggestions.
- **None:** say so and suggest at most three refinements with exact values, applied only if the requester agrees. Never change a good screen just to make it different.

Either way, keep the product's features, content and section order, and its name and real logo.

## Signs and fixes

**Surfaces and color**
- Hue gradients on backgrounds, cards, buttons or the active item, purple-to-blue above all → one neutral surface; the accent only where it means something.
- Gradient text in headings, numbers or the logo → solid text color.
- Colored glows, colored shadows, radial washes or blurred blobs behind content, neon borders → remove; depth from surface steps and hairlines.
- Glass cards with an inner highlight → a plain raised surface with a hairline.
- Many near-identical tints for text → three text roles (primary, secondary, muted) from one ramp.
- Muted text or text on the accent below 4.5:1 → darken it; muted is for meta and captions only, body text uses primary or secondary.
- Everything highlighted → one accent, used once or twice a screen.
- A beige page or framework default palette nobody chose → a neutral ramp tinted toward the product's world. In apps and dashboards, surfaces stay near grey; the world shows in the accent and the content.

**Type**
- Headings at weight 700–900 → 400 or 500, hierarchy from size and color; 600 only for rare emphasis.
- Tracked-out ALL-CAPS labels, eyebrows above headings → sentence case, normal tracking.
- Too many sizes and weights → a few sizes from a scale, two weights.
- Mixed number formats (`$48,210` beside `$124,860.40`) → one format, tabular numerals.
- Negative tracking on small text; italic for emphasis → zero or slightly open tracking; color or weight instead.
- Uppercase monospace or a stray serif as decoration → the product's type; mono only for code, data and figures.

**Icons**
- Emoji as icons, in labels, pills or counts; ✨ for anything AI → one line icon set (the project's, else lucide) or nothing.
- Icons in many sizes and colors, off their column → one size and stroke (16 or 18px, 1.5), the color of their text, a fixed icon box and gap so labels align.

**Spacing**
- One-off values (`mt-[13px]`) → steps on a 4px grid; a 2px nudge inside small controls is fine.
- Rows or sibling cards with different heights, gaps or padding → one height, one gap, one padding.
- Groups closer to their neighbours than to their own items → smaller gaps inside a group than between groups.
- Padding that ignores density → compact panels about 16, cards 20–24, page edges 24–32; navigation rows 32–36 tall, 2–4 apart, 40–44 on touch screens; hero buttons 44–48 tall, navigation buttons 32–36.

**Copy**
- Greeting headlines (`Welcome back, Damir! 👋`) → the page or period as the title.
- Exclamation marks; hype (supercharge, seamless, unlock, magic); headlines that fit any product → plain statements of what it does for whom, from the page's own facts.
- Changes without a reference (`+12%!!`) → `+12% vs last month`.
- Wordy placeholders (`Search anything...`); periods on labels and buttons → `Search`; no period on short strings.
- Fake data (`$123,456`, `[X]`) → plausible numbers and names.
- Unverifiable claims (`Loved by 10,000+ teams`) → ask; quiet and specific if real, removed if not.

**Components**
- Pills everywhere; glowing count, plan or status pills → radius by size (controls 8–10, cards 12–16, panels 14–20); counts as quiet muted text; shortcuts as small keycaps.
- Nested radii that do not add up → inner radius = outer radius − padding between them, at least 4.
- `PRO`, `New ✨`, `Beta 🚀` badges → remove, or one quiet text badge when real.
- Equal cards side by side with the same content; sparklines or icons stuffed into stat cards → vary widths (compact stats above one wide chart); a stat is its label, its figure and its change.
- Rainbow or glowing bars; several charts of the same size → one main chart, muted grid and labels, the accent only on what matters; other data smaller and different in kind (a ranked list, a short table).
- Active state as a gradient with a glow → a small surface step with a hairline.
- A gradient or sparkle logo tile → the product name as text plus a flat mark.

**Layout and heroes**
- Everything stacked and centered → long text aligned to the start; an asymmetric split or text over a large product view; center only one or two short lines.
- A split with one side left empty, or a dead empty band on the first screen → the visual gets at least half the width and the text is centered against it; a short hero is centered or lets the product view run past the bottom edge.
- Three or more actions → one primary and at most one secondary, directly under the text they belong to.
- A small screen that is the desktop zoomed down → stack in reading order with the visual after the actions; links collapse into one menu button; a dense preview shows fewer rows and columns; no text below 11px.
- A pill badge above the headline (`✨ Introducing X 2.0`) → remove, or a quiet link if it is real news.
- An app squeezed into a narrow centered column → real proportions: a 240–280 sidebar and fluid content.
- Decorative filler visuals (blobs, orbs, robots, glowing brains, generic illustrated people) → the product itself, a real photo, or nothing.

**Motion**
- `animate-pulse`, breathing glows or floating loops on things that are not live → static.
- `transition-all`, `hover:scale` on cards, bouncy springs → hover as a color or surface step, press as a slight scale down, one ease-out curve.
- Everything flying in on load; parallax → at most one short fade and rise for the main content.
- Animating width, height, top or left → transform and opacity.

## After the passes

- **Template check:** swap in another product's name. If the screen still fits, push the copy, the one rich moment and one signature detail further toward this product.
- **Fallback look:** a pure grey page, Inter and the old brand color on one button is what a cleaned-up screen drifts to when nobody decided. Let the product choose the tint, type and visual.
- Do not replace removed decoration with new decoration, or one trend with another (glass, grain, neon, bento grids).

---

Adapted from [unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky ([@heydamir](https://x.com/heydamir)), at commit 620163e, licensed under CC BY 4.0. Shortened and reworded; keep this credit in any copy or adaptation.
