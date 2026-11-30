---
name: frontend
description: Builds or changes an app's frontend UI (screen, page, component, layout, styling) from real references, verified by screenshot, with throwaway variants when the look is undecided. Use for UI work, redesigns and polish, or when the user asks for UI options, mockups or a prototype.
---

# Frontend

UI work is done when it looks right in a real render, not when the code compiles. The repo's existing screens, components and tokens are the design system: match them, and add no library the repo does not need.

## Workflow

1. **Look at references.** The repo's existing screens and any references you were given come first; when changing an existing screen, capture a before screenshot now. For a screen or pattern they do not cover, look at real products before designing: Mobbin's `search_screens` if available (reading the returned images), or screenshots found on the web. Do not design from memory; if no source is available, say so in the report.
2. **Plan the direction** before writing UI code and state it in a few lines: the one primary thing on the screen, the layout, density, what you take from each reference, and the states the change affects. Review the plan: any part that is what you would produce for any similar screen, rather than a choice made for this one, is a default. Check it against the [tells](#tells-of-generated-ui) and revise.
   - **When the direction is open**, settle it before coding: ask once if words can decide (dense or airy, dark or light); for a new or multi-region screen with an open layout, sketch a low-fi wireframe (ASCII or unstyled HTML with real labels, no color or styling) to align on regions, priority and primary action first; if they need to see it in the real app, or asked for options, build throwaway variants — read [references/variants.md](references/variants.md); otherwise (or with nobody to ask and no request for options) sketch the layout in your plan, choose yourself, state the choice, and continue.
3. **Build** structure and hierarchy first, then spacing and type, then color and states. Use realistic content from the start, including the long and the empty case.
4. **Look and fix** until it is right. This step is never skipped; see below.
5. **Report** the final screenshot paths, the references used, the direction chosen, and anything unverified or knowingly rough.

For a small change to an existing screen, steps 1 and 2 shrink to matching the neighbouring UI and capturing a before screenshot.

## Look and fix

1. Run the app, check for runtime, console or failed-asset errors, and take screenshots saved to a temp directory or another untracked path outside the source tree. Web: the `browser-automation` skill if you have it, otherwise any browser tool or a headless browser run from the shell (e.g. Playwright); capture a narrow (~390px) and a wide (~1440px) viewport for responsive UI, and both light and dark themes if the app supports both. Desktop or terminal UI: the toolkit's window grab or an OS screenshot.
2. Read each screenshot with your image tool and compare it with the plan, the references, the neighbouring UI and the tells. Force each state the change affects (hover, Tab for focus, open menus, and empty, loading and error states). Prefer browser or network mocks over editing source code to force states; if you must add code stubs, remove them afterwards and retake the final screenshot on clean code.
3. Name each defect concretely ("card padding 12 vs 24 elsewhere", "title and metric compete"), fix, and screenshot again.

Finish when a pass over fresh screenshots of every affected view and state finds nothing a user would notice. If one defect survives two fix attempts, leave it, note it for the report, and continue. If you cannot render, say so and report the UI as unverified; never claim it looks right.

## Tells of generated UI

Each of these is fine when the repo's own style or the request calls for it. They are a problem as defaults, because they appear whatever the product is:

- Content chopped into identical rounded cards, one border radius and one soft grey shadow on everything regardless of hierarchy.
- A row of three or four equal tiles (a big number over a small label, or an icon in a tinted circle over a heading).
- The framework's default font and palette untouched; gradients as decoration, purple-to-blue above all.
- A tracked-out ALL-CAPS label above every heading; one word of a headline in an accent color or italic.
- Emoji as icons; pill badges on everything; "→" appended to buttons and links.
- Everything centered, including long text and forms.
- A fade-and-slide entrance on every section and a hover lift on every card.
- Filler copy: "Welcome back!", "Get started", "Unlock the power of…", lorem ipsum.

What makes a screen specific instead: one clear primary thing found by size, weight and contrast rather than boxes; more space between groups than within them; one accent kept for what is actionable; real names and numbers. Beneath that, a floor that needs no comment in the report: responsive, visible keyboard focus, readable contrast, touch targets large enough to hit.
