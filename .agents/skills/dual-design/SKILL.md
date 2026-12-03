---
name: dual-design
description: Explore an open design problem with two independent designers from different model families in parallel, each starting fresh with no cross-contamination, then present both options side by side (Option A / Option B) for the requester to pick or combine. Has a spec/architecture mode (two read-only design proposals) and a UI mode (two isolated throwaway prototypes with screenshots and preview URLs). Use when the user names dual-design, asks for competing designs or architectural options, or before committing to a hard-to-reverse system design or major new screen/redesign.
---

# Dual design

One model asked for several options still shares its own defaults and blind spots. Two designers from different model families, starting fresh from the same problem brief, produce genuinely divergent structures. Where both converge is a strong signal; where they diverge reveals the real trade-offs.

Unlike `dual-review`, design is a matter of trade-offs and taste, not bugs with binary evidence. Never auto-merge or vote between competing designs: present them side by side so the requester can pick one or combine specific parts. Only for a purely technical best-of-N fork within already-settled requirements may the coordinator pick or combine directly on measurable evidence.

Only use `dual-design` when the choice is open and costly to reverse (a new product/screen, a major redesign, a core architecture or data model). Do not use it for routine CRUD, small edits, or already-settled designs.

## 1. Freeze the problem brief

Create an empty scratch directory outside the target repo and write one `<scratch>/prompt.md` from [references/templates.md](references/templates.md), identical for both designers: problem and goal, hard constraints, what is open, and inputs (repo paths for spec mode, or `ref-*.png` copies and target screen for UI mode). Do not include your own preferred solution, sketch, or hints about the other designer. Do not start UI mode against a spec that is still under review or changing; settle the spec first.

## 2. Run two designers in parallel

Run two fresh, independent sessions on different model families (for example, GPT and Claude) using whatever parallel mechanism your environment provides (separate threads, Peers, or subagents), with no shared conversation history. Use neutral names (`a`, `b`) for outputs, worktrees, and browser sessions so file paths do not reveal model names, and give each designer the task prompt from [references/templates.md](references/templates.md).

- **Spec / Architecture mode:** Both designers are read-only against the target repo and write only `<scratch>/design/<name>.md`. Verify nothing in the target repo changed afterwards (`git status`).
- **UI mode:** Isolate each designer in its own worktree or directory copy so neither touches the other's files or the working checkout. Each builds one throwaway prototype hosted in the real app (using `frontend` for references, visual quality, and screenshots — not multiple variants or full state polish) on its own preview port, saves screenshots to `<scratch>/design/<name>-shots/`, and writes a short design note to `<scratch>/design/<name>.md`. Treat screenshots as the required artifact and live preview URLs as optional (background servers may stop when a session ends). If nothing can run in a browser or app, fall back to standalone HTML mockups with rendered screenshots.
- **Technical fork (Best-of-N) mode:** For one implementation or technical task with several plausible solutions inside settled requirements, isolate each designer in its own worktree so both build and measure against the same brief; pick the stronger result or combine parts on evidence, have one writer integrate and verify, then remove unused worktrees.

If one designer fails, report it as failed and present the single design honestly — never present one design as two.

## 3. Compare (do not auto-merge)

Read both design notes in full (and inspect every screenshot in UI mode). Present them as **Option A** and **Option B** without model names so the choice is judged on merit (record model provenance only in the decision log after the choice, if needed). If A and B clash on a hard technical trade-off (not pure taste), you may run one focused cross-check round sending only the conflicting points between A and B so each can critique or concede before you present the comparison.

Write a short side-by-side comparison (see [references/templates.md](references/templates.md)):

- **Where both agree:** shared structure, contracts, or layout choices (strong baseline signal).
- **Where they diverge:** the concrete structural choices that differ, with what each gains and sacrifices.
- **Blind spots exposed:** risks, edge cases, or UX gaps that one design handles and the other misses.
- **Recommendation (optional):** one line with your reasoning — never a unilateral decision.

## 4. Present and hand off

Present Option A and Option B with the comparison, design doc paths, and (in UI mode) screenshot paths and preview URLs. Ask the requester to choose: **Option A**, **Option B**, or **combine specific parts** (e.g. "data model from A, API from B" or "navigation from A, main canvas from B").

After the choice:

1. Write the settled spec to `specs/<topic>.md` in the target repo (uncommitted, matching `*.md` gitignore) from the chosen proposal (or combined parts, noting what came from where and why). Keep one focused file per feature, screen, or concern (e.g. `specs/architecture.md`, `specs/fast-review-ui.md`) rather than stuffing unrelated designs into one monolithic file. Record its non-negotiable contracts and constraints in `PLAN.md` Key decisions and link the spec file in `PLAN.md` Decisions (if in LP).
2. In UI mode, stop preview servers and remove the throwaway worktrees/copies. Never promote throwaway prototype code directly into the working checkout.
3. Move from `specs/<topic>.md` into planning and slicing (`PLAN.md` / `to-tickets`), then implement cleanly from scratch against only the relevant `specs/*.md` files.
