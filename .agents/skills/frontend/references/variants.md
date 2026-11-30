# Variants

Several versions of one screen, switchable in place, so the person choosing can flip between them, pick one or take parts from each. Variants are throwaway code that answers one question about one screen.

## Build

1. **Plan.** Default to three named variants ("Sidebar layout", "Single column") that disagree about structure: layout, information hierarchy, the primary action. Colour or copy alone is not a variant. Follow the request when it says how many or what to vary.
2. **Keep them out of the working checkout.** In git, build in a separate worktree on a branch named `prototype/<name>` that is never merged (copy or link gitignored `.env`/dependencies as needed to run it). Without git, build in a copy of the app folder excluding heavy generated or media directories (`node_modules`, build caches, media), then install or build dependencies as usual.
3. **Host them in the real app.** Render the variants inside the screen that already exists, or the one the new piece would live in, keeping its data loading and navigation. A variant on an empty page always looks fine. Create a separate throwaway screen only when nothing can host them.
4. **Build each variant** as its own component, free to discard the layout; a shared header is fine, a shared layout is not. Realistic content, the repo's own components, read-only (stub anything that would change data). Good enough to judge the idea and no further: no abstractions, no extra states, equal effort on each. If two come out alike, redo one with the other's structure banned.
5. **Add a switcher** that shows the active variant's name and changes variant in place: on the web a `?variant=` search parameter plus a small control, elsewhere a hotkey or flag. Keep it clear of the UI being judged and visibly not part of it.

## Hand over

1. **See them yourself first.** Run and screenshot every variant (both viewports if responsive) and fix what is broken or unreadable; states and polish are out of scope. If you cannot render, hand them over as unverified.
2. **Commit** (git only) the variants and switcher on the prototype branch.
3. **Give** the question, where they are and how to run and switch (keep the dev server running with `?variant=` links when possible), the screenshot of each variant so the reviewer can see them before deciding, and your recommendation with its reason. Ask for the choice with your ask-the-user tool when you have one, one option per variant; an answer like "header from B, sidebar from C" is the most useful kind.
4. **Wait for the choice** when someone is there to make it. With nobody to ask: if variants were what was asked for, the hand-over ends your work; if the task is to build the screen, choose one, say why, and continue.

## After the choice

Note the question, the verdict and the prototype branch in the issue or ADR the work belongs to, or in your report. Stop any dev server running from the temporary checkout and clean it up: in git, keep the `prototype/<name>` branch and remove only the worktree from the main checkout; without git, delete the copied folder. Then rebuild the chosen design properly in the working checkout, from step 3 of the workflow; variant code is not promoted as written.
