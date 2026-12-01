# LP

## Skills

Skills live in `.agents/skills/<name>/SKILL.md`. When a skill is named, read its `SKILL.md` there.

- `better-lp`: observe how LP performed on real tasks from outside and propose the smallest improvement, preferring removal.
- `dual-design`: explore an open design problem (spec, UI, or technical best-of-N fork) with two independent models in parallel, side by side.
- `dual-review`: review finished code or UI with two independent read-only models in parallel and merge findings by evidence.
- `frontend`: build or change UI from real references, verified by screenshot.
- `to-tickets`: break a plan or spec into actionable tickets.
- `tdd`: build features or fix bugs by writing a failing test first.

## Orchestration (Lead-Peer)

Route by the first line of the incoming brief:

- `Role: Peer` → read only `orchestration/roles/peer.md` for role instructions, then the brief, issue and original plan.
- Default (any thread started by the user, or `Role: Lead`) → Lead: before doing work, read `orchestration/roles/lead.md` and `orchestration/anti-pattern.md` and decide there whether the work uses LP.

In another repo or worktree, use the absolute role-instructions path supplied in the brief.

`orchestration/AGENTS.md` is the guide to LP itself: the file map, the plugin and how LP is changed.
