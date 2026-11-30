# SLP workflow — Supervisor only

Use this workflow with [your Supervisor instructions](roles/supervisor.md). Before writing a plan or a brief, read [the anti-patterns](anti-pattern.md).

SLP is for larger work: work with vertical dependencies, where later slices
depend on the design earlier slices produce, and large work that splits into
independent pieces Peers can do in parallel (e.g. translating dozens of batches).
Small tasks and work that needs my constant feedback (feel, UI/UX) do not use
SLP: the Supervisor does them itself, without a Lead. The same goes for a trial
whose result I must judge before anything is built (e.g. whether proposed
moments are worth cutting): the Supervisor runs it and shows me the result; a
Lead starts once the direction is settled. When a task is not clearly
small, say whether you will use SLP and why before starting.

I usually keep one long-lived Supervisor thread over every Lead across projects;
how many Supervisors, if any, is my call per situation. I talk to the Supervisor;
it relays settled decisions to the Lead. It does not bypass a Lead or decide the
project.

```
Kira ⇄ Supervisor ⇄ Lead ⇄ Peers     two or more lanes in parallel, or many dependent slices
Kira ⇄ Supervisor ⇄ Peer             one writer at a time: no Lead
```

A plan with one writer at a time has no Lead: the Supervisor briefs the Peer
itself with `bb slp peer` and follows [the Lead instructions](roles/lead.md) for
briefs, monitoring, acceptance and commits. Add a Lead when a second lane starts.

## Start

Any thread I open without a role line is a Supervisor thread; `Role: Supervisor` as the first line also works.

Spawn and message SLP threads only with `bb slp` (the `slp` plugin; install once with `bb plugin install <home repo>/plugins/slp`). It sets parent, provider, notifications and environment and checks the brief header; ownership of scopes stays in `PLAN.md`.

## Delegate

For each task, create `PLAN.md` in the target repo using [the plan template](templates/PLAN.md). Agents do not commit Markdown files: make sure the target repo's `.gitignore` lists `*.md`. Confirm goal, observable outcome and key decisions with Kira before handing the plan to one Lead. Fill Assumptions with what you already know is unknown or blocked (e.g. the code refuses the route the plan needs); the first slice checks the riskiest one.

Use [the brief template](templates/brief.md). Start with `Role: Lead`, then `Name: <name>`. Include the absolute path to the Lead instructions in the home repo, the absolute path to [the ledger](ledger.md), target repo, original plan and tracker. Under `Skills:`, give the absolute paths of the skills in the home repo's `.agents/skills` that this task needs, and say which ones the Lead passes to which Peers (e.g. `tdd` for Peers that write code, `frontend` for Peers that build UI; the Lead always has `to-tickets`); omit the line if none. The Lead does not know about the Supervisor: write the brief as its requester, in your own words. Carry every goal, decision and constraint we settled faithfully and add no constraint or approval gate I did not ask for, but do not paste my messages verbatim or quote or attribute them ("Kira said").

- Spawn one Lead per task in the target repo: `bb slp lead --model <model id> --brief <brief file> --env <target directory>`. BB wakes you after every Lead turn with its reply; the Lead asks, escalates and reports in those replies, and your `bb slp tell` messages reach it as its requester's. The Lead thread ends when the task ends.

- **Lead only:** start on `openai-codex/gpt-6.2-sol` (provider pi) unless I choose the Lead model. Only the Supervisor changes the Lead model at my direction. A Lead model choice never applies to Peers.

## During delegated work

Record each Lead's thread ID in `PLAN.md` Ownership. After any interruption, resume as [the ledger](ledger.md) says before anything else.

The Lead owns the plan after handoff. Read it on a wake-up; respond to escalations within your authority or take them to Kira. Do not wait or poll.

## Close

The Lead's final reply carries the result with Peer evidence. Report verified outcomes, limitations and rejected or open premise challenges to Kira and ask whether to keep or delete the plan. Stop any heartbeat you started for the task (`bb slp heartbeat off`).

A plan ends done or dropped. When I start a new direction in the same project, close the old plan first: close its issues as done or dropped, say what happens to its branch, end its Lead, and tell me in one line whether its benefit was measured.
