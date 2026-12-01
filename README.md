# LP (Lead–Peer)

Multi-agent orchestration on BB: you talk directly to a Lead, and the Lead coordinates Peers on the task.

- `orchestration/`: the method. `roles/` (`lead.md` for triage, plan setup, delegation and close; `peer.md` for execution), `templates/` (PLAN, brief), `ledger.md` (append-only log; rules only, no entries), `anti-pattern.md` (mistakes seen on real runs and what to do instead), `AGENTS.md` (the guide for agents).
- `plugins/lp/`: the `bb lp` plugin (`peer`, `tell`, `heartbeat`). It spawns and messages Peers with the right flags and enforces that Peers do not spawn Peers.
- `.agents/skills/`: `better-lp` (improve LP from real runs), `dual-design` (Leads), `dual-review` (Leads), `to-tickets` (Leads), `tdd` (Peers that write code) and `frontend` (Peers that build UI).
- `AGENTS.md`: routes a thread to its role file by the brief's first line.

## Setup

1. Clone this repo and start agent threads in it (or copy the Orchestration section of `AGENTS.md` into your own home repo's `AGENTS.md`; keep this folder layout).
2. Install the plugin: `cd plugins/lp && npm ci`, then `bb plugin install <absolute path to plugins/lp>`.
3. Open a thread and talk directly to it as Lead.
