---
name: dual-review
description: Review finished work with two different models in parallel through pi (by default GPT via openai-codex and Claude via anthropic), each in a fresh read-only Peer thread you can watch in BB, with no context from the conversation that made the work, then merge what they found. Has a code mode (a diff or files) and a UI mode (each reviewer uses the running app in its own agent-browser session, or judges screenshots when nothing can run). Use when the user names dual-review or asks for a second opinion or an independent review, and before calling a large change or a new screen done.
---

# Dual review

Whoever made the work is its worst judge: they know what it was meant to be, so they see that instead of what is there. Two reviewers from different model families, starting fresh, miss different things. A finding both raise is almost certainly real; a finding only one raises is a lead to check.

Your own judgement of the work is written down and never decides anything.

## 1. Freeze what is reviewed

- Code: a commit range or the working-tree diff, saved to a file in a scratch directory outside the repo (`git diff <base> > <scratch>/change.diff`), and the repo as the reviewers' working directory so they can read around it.
- UI: the app running at a local URL that stays up for the whole review, plus the reference images copied into an empty scratch directory, which is the reviewers' working directory (see [UI mode](#ui-mode)).

Do not review work that is still changing; finish your own pass first.

## 2. Write the prompt

One prompt file, the same for both reviewers:

- What the work is for, in one or two sentences from the requester's goal. Not how you built it, not what you changed, not what you think is weak: anything you say there becomes what they look for.
- What to review (the diff path, or the app at its URL and the reference images by path).
- The rubric: code mode — correctness, broken invariants and edge cases, security, tests that do not test, needless complexity, mismatch with the repo's existing patterns; UI mode — below.
- The output: a list of findings, each with severity (blocker, should fix, minor), where (file:line, or image name and region), the evidence, and the smallest fix. Then "Say nothing about what is fine. If you find nothing, say so." Do not ask for a score in code mode.
- "Write your review file and your screenshots; modify nothing else."

## 3. Run both in parallel

Each reviewer is a BB Peer thread, so the requester can open it and watch every step. There is no other way to run this skill: outside BB, say so and stop. Only a Lead runs it, since only a Lead spawns Peers; anyone else reports the work as not independently reviewed and leaves the review to a Lead.

By default the two models are `openai-codex/gpt-6.2-sol` and `anthropic/claude-opus-5-5` (`bb provider models pi` lists the others). Keep the two from different model families, and when you can, different from the one that made the work.

Copy the prompt, the reference images and nothing else into an empty scratch directory outside every repo (it must have no AGENTS.md above it, so the reviewer starts with no context). In code mode the reviewed repo is the reviewers' `--env` instead, and the prompt and review files stay in the scratch directory. For each of the two models, write a brief in the scratch directory and spawn it:

```sh
bb slp peer --model <provider/id> --title "Review <name>: <what>" --env <scratch> --brief <scratch>/brief-<name>.md
```

`<name>` is a short name for the reviewer made of letters only (`gpt`, `claude`), not the model id: it names files and the browser session, which accept no dots or slashes.

The brief, one per model:

```
Role: Peer
Role instructions: Read <home repo>/orchestration/roles/peer.md before acting.

# Brief: <what is reviewed>

## Goal
Follow the review instructions in <scratch>/prompt.md. Images: <absolute paths>.

## Scope
Your role is review (read-only); you own only <scratch>/review/<name>.md and <scratch>/review/<name>-shots/. Change no other file.

## Done when
- Output: the review in <scratch>/review/<name>.md, in the format the instructions ask; your reply gives the path. Budget: one review pass.
```

In UI mode, add to Goal:

```
Use the app at <URL> as a first-time user would, driving it only with the `agent-browser` CLI (run `agent-browser skills get core` first if you do not know it). Pass `--session review_<name> --allowed-domains <URL host, plus any host the page loads fonts or assets from>` on every command, and use the shell for nothing else. Set the viewport for each width you check, reach states by using the app (click, type, Tab, resize), and read `agent-browser console` and `agent-browser errors`. Save every screenshot you cite in <scratch>/review/<name>-shots/ and name it in your findings. Close the session when done. If the browser does not start, stop and report that: do not read the page's source or use another tool instead.
```

BB wakes you after each reviewer turn; do not poll. Merge once both review files exist. A reviewer that stops early or asks a question gets one `bb slp tell` reply. One that fails (a provider not signed in, a browser that does not start) is reported as failed: say so and continue with one; never present one review as two. The read-only limit lives only in the brief, so check afterwards that nothing outside the scratch directory changed (`git status` in the reviewed repo).

## 4. Merge

Read both reviews in full, then sort every finding:

- **Both raised it:** accept it.
- **One raised it:** check it yourself against the code or the screenshot. Accept it if the evidence holds, reject it with a one-line reason if it does not. Severity does not decide; evidence does.
- **They contradict:** settle it with evidence (run the code, read the line, look at the pixels), not with a vote, and not with your prior intent.

A Lead runs no checks and edits nothing itself: it briefs a Peer to check the single-reviewer findings and to fix the accepted ones. Run the review again only after substantial fixes, at most two rounds, with fresh output directories; past that, report what is left.

## 5. Report

A table of findings: what, where, raised by (which model, or both), accepted or rejected and why, fixed or open. Then the models used, any reviewer that failed, and your own earlier verdict next to theirs, so the gap is visible.

## UI mode

Each reviewer uses the app as a first-time user would, in its own `agent-browser` session: it opens the URL, clicks, types, tabs and resizes on its own, and screenshots what it cites. They get no code, no plan, no description of what changed and no score of yours. Using the app, not your screenshots, is the point: they reach states you did not think to capture.

**Inputs:** the URL of the screen under review, with the data it needs already there (a seeded account, a mock server); the reference images, named `ref-*.png`, in the scratch directory and listed in the brief. Never pass credentials you would not hand a stranger. In the prompt: one sentence on who uses the screen and what for, the widths and themes the app supports, and the states to reach (empty, loading, error, open menus) with how to get there if it is not obvious. With nothing that runs in a browser (a desktop or terminal UI), fall back to screenshots of every affected view and state, named so the name says which (`settings-390-dark-empty.png`), listed in the brief the same way.

**Ask each reviewer** with [references/ui-rubric.md](references/ui-rubric.md), pasted into the prompt: first look and the main task, the same task as two personas with the choices counted at each step, Nielsen's ten heuristics scored 0–4, defects with screenshot and region, the `frontend` tells, what the references do better, and a score out of 10 per dimension.

**Done** when neither reviewer raises a finding a user would notice that you have not fixed or rejected with evidence. Scores never declare it done.
