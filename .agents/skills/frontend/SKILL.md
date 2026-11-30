---
name: frontend
description: Builds or changes an app's frontend UI (screen, page, component, layout, styling) from real references, verified by screenshot, with throwaway variants when the look is undecided. Use for UI work, redesigns and polish, or when the user asks for UI options, mockups or a prototype.
---

# Frontend

UI work is done when it looks right in a real render, not when the code compiles. The repo's existing screens, components and tokens are the design system: match them, and add no library the repo does not need.

## Workflow

1. **Look at references.** The repo's existing screens and any references you were given come first; when changing an existing screen, capture a before screenshot now. For a screen or pattern they do not cover, look at real products before designing: Mobbin if available (`search_screens` for app screens, `search_sections` for the parts of a marketing page, `search_flows` for multi-step tasks; read the returned images), or full-page screenshots of real sites you capture yourself. Do not design from memory; if a source needs a sign-in or blocks you, name it in the report so the requester can open it, and if none is available, say so. For motion (transitions, micro-interactions), use reference videos: step through them frame by frame, list each effect with its timing and easing, and take from several rather than copying one 1:1.
2. **Plan the direction** before writing UI code and state it in a few lines: the one primary thing on the screen, the layout, density, what you take from each reference, and the states the change affects. Review the plan: any part that is what you would produce for any similar screen, rather than a choice made for this one, is a default. Check it against the [tells](#tells-of-generated-ui) and revise.
   - **When no existing UI sets the style** (a new product, a standalone page), the plan starts with the five Direction lines in [references/unslop.md](references/unslop.md): product, character, world, moments, signature. Then swap another product's name into the plan: if it still fits, it is the fallback look (a grey page, a default sans, one colored button), so revise.
   - **When the direction is open**, settle it before coding: ask once if words can decide (dense or airy, dark or light); for a new or multi-region screen with an open layout, sketch a low-fi wireframe (ASCII or unstyled HTML with real labels, no color or styling) to align on regions, priority and primary action first; if they need to see it in the real app, or asked for options, build throwaway variants — read [references/variants.md](references/variants.md); otherwise (or with nobody to ask and no request for options) sketch the layout in your plan, choose yourself, state the choice, and continue.
3. **Build** structure and hierarchy first, then spacing and type, then color and states. Use realistic content from the start, including the long and the empty case.
4. **Look and fix** until it is right. This step is never skipped; see below.
5. **Report** the final screenshot paths, the references used, the direction chosen, and anything unverified or knowingly rough.

For a small change to an existing screen, steps 1 and 2 shrink to matching the neighbouring UI and capturing a before screenshot, and Look and fix covers only the views, states and colors the change touches.

When asked to polish, clean up or de-AI an existing screen, read [references/unslop.md](references/unslop.md) first: step 2 starts with its audit, which also sizes the job.

## Look and fix

1. Run the app, check for runtime, console or failed-asset errors, and take screenshots saved to a temp directory or another untracked path outside the source tree. Web: the `browser-automation` skill if you have it, otherwise any browser tool or a headless browser run from the shell (e.g. Playwright); capture a narrow (~390px) and a wide (~1440px) viewport for responsive UI, and both light and dark themes if the app supports both. Desktop or terminal UI: the toolkit's window grab or an OS screenshot.
2. Read each screenshot with your image tool and compare it with the plan, the references, the neighbouring UI and the tells.
3. Force each state the change affects, with one screenshot per state:
   - hover on each kind of link and button
   - focus, by pressing Tab through the whole view
   - open menus, dialogs and popovers
   - empty, loading and error

   Prefer browser or network mocks over editing source code to force states; if you must add code stubs, remove them afterwards and retake the final screenshot on clean code.
4. Do the screen's main task as a first-time user, start to end, reading the copy as you go. Note where you hesitate: a control that does not do what its label says, a choice the screen gives no way to make, something promised in one place and missing where the user acts on it (a headline feature absent from the plan they would pick; a filter that is not in the export). A defect found here outranks any visual one.
5. Measure what the eye misjudges, in the browser: the contrast of each text color on its background (4.5:1, or 3:1 for large text), and for responsive UI that at 320px wide `document.documentElement.scrollWidth` equals the viewport width.
6. Name each defect concretely ("card padding 12 vs 24 elsewhere", "title and metric compete"), fix, and screenshot again.

Finish when a pass over fresh screenshots of every affected view and state finds nothing a user would notice. A new screen or a large change then needs an independent review: you are the worst judge of what you built. Only a Lead runs the `dual-review` skill (UI mode), since only a Lead spawns Peers. Anyone else reports the screen as not independently reviewed, with the URL or the command that runs it. If one defect survives two fix attempts, leave it, note it for the report, and continue. If you cannot render, say so and report the UI as unverified; never claim it looks right.

## Tells of generated UI

Each of these is fine when the repo's own style or the request calls for it. They are a problem as defaults, because they appear whatever the product is. Their usual fixes and exact values are in [references/unslop.md](references/unslop.md).

- Content chopped into identical rounded cards, one border radius and one soft grey shadow on everything regardless of hierarchy; cards inside cards.
- A row of three or four equal tiles (a big number over a small label, or an icon in a tinted circle over a heading); sparklines or icons stuffed into stat cards.
- The framework's default font and palette untouched; gradients as decoration, purple-to-blue above all; gradient text; colored glows, blobs behind content, glass cards.
- A tracked-out ALL-CAPS label above every heading; one word of a headline in an accent color or italic; headings at weight 700–900.
- Uppercase monospace text as decoration; a serif font dropped in for no reason; a beige background.
- 01 / 02 / 03 counters on sections or steps; glowing orbs, blurred blobs or rings as decoration.
- Generic illustrated people (flat SVG figures) where a real photo, product shot or logo belongs; em dashes sprinkled through UI copy.
- Emoji as icons; pill badges on everything; "→" appended to buttons and links.
- Everything centered, including long text and forms.
- A fade-and-slide entrance on every section; a hover lift or scale on every card; `transition-all`; pulsing or looping things that are not live.
- Filler copy: "Welcome back!", "Get started", "Unlock the power of…", exclamation marks, lorem ipsum, `$123,456`.

What makes a screen specific instead: one clear primary thing found by size, weight and contrast rather than boxes; more space between groups than within them; one accent kept for what is actionable; real names and numbers. Beneath that, a floor that needs no comment in the report: spacing on a 4px grid, responsive, visible keyboard focus, measured contrast, targets of 40–44px on touch screens.
