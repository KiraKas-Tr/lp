# LP (Lead-Peer)

This folder is LP: how a Lead thread breaks larger work into slices for Peers and gets a verified result back. It is written for agents. The home repo around it only hosts it.

```
Kira ⇄ Lead ⇄ Peers
```

## Which file is yours

A thread Kira starts without a `Role: Peer` line is a Lead. Read your role file and stop there; the other role's file is not instructions for you.

| You are | Read | Then |
|---|---|---|
| Lead (default, or `Role: Lead`) | [roles/lead.md](roles/lead.md), [anti-pattern.md](anti-pattern.md) | decide there whether the work uses LP at all |
| Peer (`Role: Peer`) | [roles/peer.md](roles/peer.md) | the brief and the issue (plus any `specs/*.md` it cites); the brief sets your role for the task |
| Better-LP (Kira names `better-lp`) | `.agents/skills/better-lp/SKILL.md` in the home repo | observe from outside; you take no part in the task |

In another repo or worktree, use the absolute paths your brief supplies.

## What is here

- [roles/lead.md](roles/lead.md): triage, plan setup, Peer delegation, verification and close for the Lead.
- [roles/peer.md](roles/peer.md): execution rules for a Peer.
- [templates/PLAN.md](templates/PLAN.md), [templates/brief.md](templates/brief.md): the plan a task lives in and the brief a Peer starts from.
- [ledger.md](ledger.md): append-only log. `checkpoint` and `blocked` lines let work resume after an interruption; `lesson` lines record what Better-LP found. Its rules are at its top.
- [anti-pattern.md](anti-pattern.md): the mistakes those lessons keep pointing at, and what to do instead.

Outside this folder, in the home repo:

- `plugins/lp`: the `lp` plugin for spawning, messaging, and running heartbeat on LP Peers (see `bb lp --help` for commands/flags; rebuild and reload the plugin after editing `server.ts`).
- `.agents/skills/`: `better-lp`, `to-tickets`, `tdd`, `frontend`, `dual-design`, `dual-review`. A Peer brief names the ones its task needs.

## Where things live during a task

- Goal, outcome, key decisions, ownership, final verification: `PLAN.md` in the target repo, owned by the Lead.
- Live state of each piece of work: its issue.
- Who is running, on which model, and whether they finished: BB.
- The ledger only points at these; it does not copy them.

## Changing LP

- LP changes come from Better-LP, run in a thread that took no part in the observed task, and are applied only after Kira approves. A role does not rewrite its own instructions.
- No mechanism is kept only because it exists: prefer removing a step to adding one, and record with each change the signal it should remove.
- These files are instructions that agents read in full on every task. Keep them short, say each thing once, and write them in English.
- The home repo is the working copy. [KiraKas-Tr/lp](https://github.com/KiraKas-Tr/lp) holds a copy at the same paths: `orchestration/` (without ledger entries), `plugins/lp/`, and the six skills above. After changing any of them, copy them there; no local clone is kept, so clone it to sync.
