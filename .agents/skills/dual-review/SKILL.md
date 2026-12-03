---
name: dual-review
description: Review finished work with two independent reviewers from different model families in parallel, each starting fresh in a read-only session with no context from the conversation that made the work, then merge what they found. Has a code mode (a diff or files) and a UI mode (each reviewer uses the running app in its own agent-browser session, or judges screenshots when nothing can run). Use when the user names dual-review or asks for a second opinion or an independent review, and before calling a large change or a new screen done.
---

# Dual review

Whoever made the work is its worst judge: they know what it was meant to be, so they see that instead of what is there. Two reviewers from different model families, starting fresh, miss different things. A finding both raise is almost certainly real; a finding only one raises is a lead to check.

Your own judgement of the work is written down and never decides anything.

## 1. Freeze what is reviewed

Create an empty scratch directory outside every repo (with no `AGENTS.md` above it so reviewers start with no prior context):

- **Code:** save the commit range or working-tree diff to `<scratch>/change.diff` (`git diff <base> > <scratch>/change.diff`), and run reviewers with the repo as their working directory so they can read around it.
- **UI:** keep the app running at a local URL for the whole review, copy reference images (`ref-*.png`) into `<scratch>`, and run reviewers with `<scratch>` as their working directory (see [UI mode](#ui-mode)).

Do not review work that is still changing; finish your own pass first.

## 2. Write the prompt

Write one `<scratch>/prompt.md` from [references/templates.md](references/templates.md), identical for both reviewers:

- What the work is for, in one or two sentences from the requester's goal — never how you built it, what you changed, or what you think is weak.
- What to review (the diff path, or the app URL and reference image paths).
- The rubric: code mode — correctness, broken invariants and edge cases, security, tests that do not test, needless complexity, mismatch with the repo's existing patterns; UI mode — [references/ui-rubric.md](references/ui-rubric.md) pasted into the prompt.
- Output format: findings with severity (`blocker`, `should fix`, `minor`), location (`file:line` or screenshot and region), evidence, and smallest fix. Say nothing about what is fine; do not ask for a score in code mode.

## 3. Run both in parallel

Run two fresh, independent read-only sessions on different model families (for example, GPT and Claude — and when possible, different from the model that made the work) using whatever parallel mechanism your environment provides (separate threads, Peers, subagents, or a runner script).

Use short neutral names (`a`, `b`) for review files and browser sessions, and give each reviewer the task prompt from [references/templates.md](references/templates.md).

If one reviewer fails (provider unavailable, browser fails to start), report it as failed and continue with one; never present one review as two. Afterwards, verify nothing outside the scratch directory changed (`git status` in the reviewed repo).

## 4. Merge

Read both reviews in full, then sort every finding:

- **Both raised it:** accept it.
- **One raised it:** check it against the code or screenshot. Accept it if the evidence holds, reject it with a one-line reason if not. Evidence decides, not severity.
- **They contradict:** settle it with evidence (run the code, read the line, look at the pixels), not with a vote or prior intent. If evidence still leaves ambiguity, run at most one focused cross-check round sending only the conflicting points from A to B and B to A so each can rebut or concede before you decide.

Run the review again only after substantial fixes, at most two rounds, with fresh output directories; past that, report what is left.

## 5. Report

A table of findings: what, where, raised by (which model, or both), accepted or rejected and why, fixed or open. Then the models used, any reviewer that failed, and your own earlier verdict next to theirs, so the gap is visible.

## UI mode

Each reviewer uses the app as a first-time user would, in its own `agent-browser` session: it opens the URL, clicks, types, tabs and resizes on its own, and screenshots what it cites. They get no code, no plan, no description of what changed and no score of yours. Using the app, not your screenshots, is the point: they reach states you did not think to capture.

- **Inputs:** the URL of the screen under review with seeded or mocked data ready (never pass credentials you would not hand a stranger); reference images named `ref-*.png` in `<scratch>`. In the prompt: one sentence on who uses the screen and what for, supported widths and themes, and the states to reach (empty, loading, error, open menus) with how to reach them if not obvious. With nothing that runs in a browser (a desktop or terminal UI), fall back to screenshots of every affected view and state (`settings-390-dark-empty.png`), listed in the prompt.
- **Rubric:** paste [references/ui-rubric.md](references/ui-rubric.md) into the prompt with step 5 filled in.
- **Done:** when neither reviewer raises a finding a user would notice that has not been fixed or rejected with evidence. Scores never declare it done.
