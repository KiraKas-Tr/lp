# Dual review templates

## Review prompt (`<scratch>/prompt.md`)

Same file for both reviewers. Describe only the goal and what to review — never how you built it, what you changed, or what you suspect is weak.

```markdown
# Review: <what>

## Context
<1–2 sentences: what this work is for, from the requester's goal.>

## What to review
- <Code mode: path to `<scratch>/change.diff`, plus any key entry files if needed>
- <UI mode: app URL, supported widths/themes, states to reach and how, plus `ref-*.png` paths>

## Rubric
<Code mode: correctness, broken invariants and edge cases, security, tests that do not test, needless complexity, mismatch with the repo's existing patterns.>
<UI mode: paste the full contents of `references/ui-rubric.md` with step 5 filled in.>

## Output format
List each finding with:
- **Severity:** `blocker` | `should fix` | `minor`
- **Where:** `file:line` (code mode) or screenshot filename and region (UI mode)
- **Evidence:** concrete observation (code path, input/output, console error, or pixels)
- **Smallest fix:** minimal change that resolves it

Say nothing about what is fine. If you find nothing, say so.
<Code mode: Do not include a score.>
Write your review file and your screenshots; modify nothing else.
```

## Code reviewer task

```markdown
# Review: <what>

## Goal
Follow the review instructions in <scratch>/prompt.md.

## Scope
Read-only review; you own only <scratch>/review/<name>.md. Modify no other file.

## Done when
- Review written to <scratch>/review/<name>.md in the requested format.
- Reply with the path. Budget: one review pass.
```

## UI reviewer task

```markdown
# UI review: <what>

## Goal
Follow the review instructions in <scratch>/prompt.md. Reference images: <absolute paths to ref-*.png>.

Use the app at <URL> as a first-time user would, driving it only with the `agent-browser` CLI (run `agent-browser skills get core` first if you do not know it). Pass `--session review_<name> --allowed-domains <URL host, plus any host the page loads fonts or assets from>` on every command, and use the shell for nothing else. Set the viewport for each width you check, reach states by using the app (click, type, Tab, resize), and read `agent-browser console` and `agent-browser errors`. Save every screenshot you cite in <scratch>/review/<name>-shots/ and name it in your findings. Close the session when done. If the browser does not start, stop and report that: do not read the page's source or use another tool instead.

## Scope
Read-only review; you own only <scratch>/review/<name>.md and <scratch>/review/<name>-shots/. Modify no other file.

## Done when
- Review written to <scratch>/review/<name>.md and cited screenshots in <scratch>/review/<name>-shots/.
- Reply with the path. Budget: one review pass.
```
