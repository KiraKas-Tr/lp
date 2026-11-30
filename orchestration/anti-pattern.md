# SLP anti-patterns

Ways SLP work went wrong while every single task looked fine. The `lesson` lines in [the ledger](ledger.md) are the evidence; this file is what to do differently. Better-SLP keeps it: an entry is added when a lesson repeats or generalizes, and removed when a rule or tool makes it impossible.

Each entry: what it looks like, what it cost, what to do instead.

## Planning

### 1. Locking the solution before the outcome
- Looks like: a task named after a tool or design ("implement the WebSocket server", "search via Data API"). Every agent after that optimizes the chosen thing; nobody can say it is the wrong thing.
- Cost here: Clipper-Studio got an architecture refactor and three interface rebuilds before any AI feature was tried; the project was dropped after six plans (2026-11-30).
- Instead: write the outcome the requester needs, list the solution under Current design choices, and keep a path for evidence to travel back up. A named solution is a key decision only when the requester confirms it is a requirement.

### 2. Phases that exist for the plan, not the system
Not yet seen in the ledger.
- Looks like: a change inside one codebase split into phases that keep the old and new path alive together, with adapters and compatibility code between them. Later agents read that temporary state as intended architecture and add tests and features on it.
- Instead: take the shortest path to the final state that stays correct. For each step ask what breaks if it is skipped; "the plan looks less tidy" is not an answer. Temporary code is recorded in `PLAN.md` Decisions with the issue that removes it.

### 3. A plan that is the implementation written in Markdown
Not yet seen in the ledger.
- Looks like: a brief that names files, helpers and call order. The Peer translates it instead of reading the code, and an unchecked guess becomes a constraint.
- Instead: lock the contract (what an API promises, invariants, data ownership, error semantics, the test that proves it). Leave everything inside one owner's scope to that owner. Review asks whether contract and outcome hold, not whether the code matches the plan.

### 4. Slicing by mechanism
- Looks like: one slice builds a channel, others build the things that use it; a criterion that spans slices is accepted on a partial demonstration.
- Cost here: PLAN-ARCH T5 passed "data changes appear from events" with job events only; the gap surfaced at T8 and cost a writer round (2026-11-25).
- Instead: each acceptance criterion names the one task that proves it end to end.

### 5. The known blocker goes last
- Looks like: the plan needs a route the code or a provider refuses, everyone knows it at the start, and the work begins with everything else.
- Cost here: discovery-live spent 4.5 hours and three review rounds on fixtures, then ended blocked on the YouTube route that was refused before the Lead was spawned (2026-11-26). The opposite worked: PLAN-ARCH ran its assumption trials first and they changed the design (2026-11-25).
- Instead: put it in Assumptions before handoff; the first slice checks the riskiest one.

### 6. A feedback-driven trial run as a delegated project
- Looks like: every step produces something the requester must look at and judge by feel, and each of those turns crosses Supervisor, Lead and Peer.
- Cost here: PLAN-AI, three days, one of six issues closed; the useful results all came from the requester asking for a real artifact (2026-11-30).
- Instead: the Supervisor runs the trial itself and shows the result. A Lead starts once the direction is settled; a plan with one writer at a time has no Lead at all.

## Delegating

### 7. Inventing a gate
- Looks like: a concern nobody listed as a hard constraint (cost, licence, terms of service, missing proof) stops the work or becomes an approval the requester must give, sometimes once per run.
- Cost here: three times. A Lead rejected a verified result for breaking a constraint it had added itself (2026-11-23). A Lead refused the provider route the requester had confirmed (2026-11-26). A Lead asked for approval per run on a cent-sized trial for three days after the requester said to run everything (2026-11-30).
- Instead: carry hard constraints as given. Anything else is a risk named in the reply. A budget is permission to spend inside it; ask once per budget.

### 8. A decision that lives outside the plan
- Looks like: a requirement stated in chat or a side document, or a requester's direction passed on as "a challenge to weigh".
- Cost here: a UI reference kept only in a design brief was skipped while "all acceptance checks pass"; a provider choice was overruled by the Lead (2026-11-20).
- Instead: the Supervisor settles it with the requester and writes it under Key decisions; final verification checks each key decision, not only the listed checks.

### 9. One Peer holding a whole feature
- Looks like: a task that bundles measure, cause, fix and new checks, with a direction left open.
- Cost here: one turn of 2 h 20 min that had to be steered mid-way, and 91 MB of evidence (2026-11-25).
- Instead: one result per task, checkable in one line, with a budget the Peer can count. Where the next step depends on the result, end the task there.

## Running

### 10. One Peer thread for everything
- Looks like: the plan is sliced, yet one Peer does the slices one after another, and the next similar task is sent to the same old thread.
- Cost here: UI-simplify D2, D3 and a later fix on one thread; discovery-live 01, 02 and three repairs on one thread; PLAN-AI one thread for offline prep, clip search, export test, framing and the Modal harness. Independent slices waited in line, and each task inherited the last one's context (2026-11-26 to 2026-11-30).
- Instead: tasks that do not wait on each other start together, one Peer each; every task gets a new thread; return to a thread only to repair or resume that same task.

### 11. Reporting the assignment, not the result
- Looks like: "the Peer is checking X" passed up the chain, a status line per tick, or silence while the next move is the requester's.
- Cost here: the requester asking "is it done", "what do you need", "why did it stop" (2026-11-20, 2026-11-30).
- Instead: reply when there is a result, a blocker or a question. When blocked on the requester, say exactly what is needed from them, once, and make it the first line.

### 12. Trusting silence
- Looks like: reassigning write access because the old writer went quiet; assuming a finished child reported back; assuming a message was delivered.
- Cost here: overlapping edits from two writers; a finished result never surfaced; every message lost to a stdin quirk (2026-11-20).
- Instead: get an explicit stop confirmation with changed files; spawn and message only through `bb slp`.

## Verifying

### 13. Accepting on the writer's numbers
- Looks like: a slice accepted on what its writer measured; a number a check prints but does not gate.
- Cost here: a latency step entered at T4, passed five slices, and was only caught by the end verifier, followed by 3 hours of diagnosis (2026-11-25). Independent review has paid for itself every time it ran: defects that 331 and 384 passing tests missed (2026-11-26).
- Instead: keep the independent verifier on the combined result. A number a gate prints is gated or dropped in the slice that adds it.

### 14. Rigor on something nobody can use yet
- Looks like: full independent verification of a path whose live route is unproven, or evidence kept because it was produced.
- Cost here: 185 MB of uncommitted raw evidence; verification code about as large as the product in a personal app (2026-11-25, 2026-11-30).
- Instead: prove the route first (entry 5). Evidence is the Peer's reply and the issue comment; no evidence folder, and raw output stays outside every repo.

## Closing

### 15. Plans that never end
- Looks like: a plan left "blocked" with its branch unmerged and issues open while the next plan starts; a promised benefit never measured.
- Cost here: six plans in eleven days, the first plan's benefit still "not measured" when the project was removed (2026-11-30).
- Instead: a plan ends done or dropped. Before a new direction, close the old plan's issues, say what happens to its branch, and say in one line whether its benefit was measured.
