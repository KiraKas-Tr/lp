# SLP (Supervisor-Lead-Peer)

This folder is SLP: how one Supervisor thread hands larger work to a Lead and Peers and gets a verified result back. It is written for agents. The home repo around it only hosts it.

```
Kira ⇄ Supervisor ⇄ Lead ⇄ Peers     two or more lanes in parallel, or many dependent slices
Kira ⇄ Supervisor ⇄ Peer             one writer at a time: no Lead
```

## Which file is yours

Your role is the first line of the brief you were given. Read your file and stop there; the other roles' files are not instructions for you.

| You are | Read | Then |
|---|---|---|
| Supervisor (`Role: Supervisor`, or no role line) | [SLP.md](SLP.md), [roles/supervisor.md](roles/supervisor.md), [anti-pattern.md](anti-pattern.md) | decide there whether the work uses SLP at all |
| Lead (`Role: Lead`) | [roles/lead.md](roles/lead.md), [anti-pattern.md](anti-pattern.md) | the brief and the original plan |
| Peer (`Role: Peer`) | [roles/peer.md](roles/peer.md) | the brief, the issue and the original plan; the brief sets your role for the task |
| Better-SLP (Kira names `better-slp`) | `.agents/skills/better-slp/SKILL.md` in the home repo | observe from outside; you take no part in the task |

In another repo or worktree, use the absolute paths your brief supplies.

## What is here

- [SLP.md](SLP.md): the workflow for the Supervisor: when to use SLP, delegate, run, close.
- [roles/](roles/): one instruction file per role.
- [templates/PLAN.md](templates/PLAN.md), [templates/brief.md](templates/brief.md): the plan a task lives in and the brief a Lead or Peer starts from.
- [ledger.md](ledger.md): append-only log. `checkpoint` and `blocked` lines let work resume after an interruption; `lesson` lines record what Better-SLP found. Its rules are at its top.
- [anti-pattern.md](anti-pattern.md): the mistakes those lessons keep pointing at, and what to do instead.

Outside this folder, in the home repo:

- `plugins/slp`: the `bb slp` plugin (`lead`, `peer`, `tell`, `heartbeat`). Spawn and message SLP threads only through it. Installed from that path; after editing `server.ts`, run `bb plugin build plugins/slp` and `bb plugin reload slp`.
- `.agents/skills/`: `better-slp`, `to-tickets`, `tdd`, `frontend`. A brief names the ones its task needs.

## Where things live during a task

- Goal, outcome, key decisions, ownership, final verification: `PLAN.md` in the target repo, owned by the Lead after handoff.
- Live state of each piece of work: its issue.
- Who is running, on which model, and whether they finished: BB (`bb thread list --parent-thread <id>`, `bb thread show <id>`).
- The ledger only points at these; it does not copy them.

## Changing SLP

- SLP changes come from Better-SLP, run in a thread that took no part in the observed task, and are applied only after Kira approves. A role does not rewrite its own instructions.
- No mechanism is kept only because it exists: prefer removing a step to adding one, and record with each change the signal it should remove.
- These files are instructions that agents read in full on every task. Keep them short, say each thing once, and write them in English.
- The home repo is the working copy. [KiraKas-Tr/slp](https://github.com/KiraKas-Tr/slp) holds a copy at the same paths: `orchestration/` (without ledger entries), `plugins/slp/`, and the four skills above. After changing any of them, copy them there; no local clone is kept, so clone it to sync.
