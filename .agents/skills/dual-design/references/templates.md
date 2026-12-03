# Dual design templates

## Problem brief (`<scratch>/prompt.md`)

Same file for both designers. If `INTENT.md` exists in the target repo, derive `Problem & goal`, `Hard constraints`, and `What is open` directly from it and list `INTENT.md` under `Inputs`. Include no preferred solution, sketch, or mention of the other designer.

```markdown
# Design brief: <what>

## Problem & goal
<2–3 sentences: what the user or system needs and why.>

## Hard constraints
- <non-negotiable requirements, existing contracts, stack, viewports/themes, or scale/latency limits>

## What is open
- <the design choices the designer owns>

## Inputs
- <repo paths to inspect (spec mode), or ref-*.png paths and target route/screen (UI mode)>
```

## Spec / Architecture designer task

```markdown
# Design: <what>

## Goal
Follow the design brief in <scratch>/prompt.md. Read the relevant repo files first, then write one concrete design proposal to <scratch>/design/<name>.md.

## Scope
Read-only on the repo; write only <scratch>/design/<name>.md. Modify no repo files and write no implementation code.

## Done when
- <scratch>/design/<name>.md covers:
  1. Core architecture / data model
  2. Boundaries and contracts
  3. Key trade-offs and what this design intentionally gives up
  4. Main risks and edge cases
  5. Migration or rollout impact (if changing an existing system)
- Reply with the file path. Budget: one design pass.
```

## UI designer task

```markdown
# UI design: <what>

## Goal
Follow the design brief in <scratch>/prompt.md. References: <absolute paths to ref-*.png>. Build one complete throwaway prototype of your best direction hosted in the real app (realistic content, stubbed mutations, no extra abstractions, no extra variants, and no full state polish — if using `frontend`, apply it only for references, visual quality, and screenshots). Run it on port <unique port> and capture screenshots of every required viewport/theme into <scratch>/design/<name>-shots/. Write a short design note to <scratch>/design/<name>.md explaining your direction, layout hierarchy, what you took from references, and what is stubbed.

## Scope
Work only inside your isolated worktree/copy, <scratch>/design/<name>.md, and <scratch>/design/<name>-shots/. Do not commit or touch the main checkout.

## Done when
- Screenshots saved in <scratch>/design/<name>-shots/ (required)
- Design note saved in <scratch>/design/<name>.md
- Reply with the paths and (if still running) preview command/URL. Budget: one design pass.
```

## Side-by-side comparison

```markdown
## Option A vs Option B

- **Artifacts:**
  - Option A: <design doc path> [| <screenshots> | <preview URL>]
  - Option B: <design doc path> [| <screenshots> | <preview URL>]
- **Where both agree:** <shared structure or contracts>
- **Where they diverge:**
  | Dimension | Option A | Option B |
  |---|---|---|
  | <choice 1> | <approach + trade-off> | <approach + trade-off> |
- **Blind spots exposed:** <what A catches that B misses, and vice versa>
- **Recommendation (optional):** <1 line with reason>
```
