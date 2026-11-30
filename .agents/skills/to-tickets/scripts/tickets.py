#!/usr/bin/env python3
"""Publish an approved set of tickets in one call.

    python tickets.py TICKETS.json --local [ROOT]              one file per ticket under ROOT/.scratch/<feature>/issues/
    python tickets.py TICKETS.json --github OWNER/REPO         one GitHub issue per ticket (needs `gh`)
        [--label NAME ...] [--parent NUMBER] [--dry-run]

TICKETS.json:
    {"feature": "live-discovery",
     "tickets": [{"key": "search", "title": "...", "what": "...", "criteria": ["...", "..."], "blocked_by": []},
                 {"key": "apify", "title": "...", "what": "...", "criteria": ["..."], "blocked_by": ["search"]}]}

Tickets are published blockers first, so every "Blocked by" names a real file or
issue number. Prints key -> file or issue, then the frontier: the tickets that
can start now. Exit 2 on a bad file (unknown key, cycle, missing field).
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

STATUS = "ready | Owner: unassigned | Evidence: none yet | Next: claim when unblocked"


def fail(message: str) -> "NoReturn":
    print(f"ERROR: {message}", file=sys.stderr)
    sys.exit(2)


def slug(text: str) -> str:
    plain = unicodedata.normalize("NFKD", text.replace("đ", "d").replace("Đ", "D"))
    plain = "".join(c for c in plain if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "-", plain.lower()).strip("-")[:50] or "ticket"


def load(path: Path) -> tuple[str, list[dict]]:
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as error:
        fail(f"cannot read {path}: {error}")
    tickets = data.get("tickets")
    if not isinstance(tickets, list) or not tickets:
        fail('"tickets" must be a non-empty list.')
    keys = [t.get("key") for t in tickets]
    for ticket in tickets:
        for field in ("key", "title", "what"):
            if not isinstance(ticket.get(field), str) or not ticket[field].strip():
                fail(f'ticket {ticket.get("key", "?")!r} needs a non-empty "{field}".')
        if not ticket.get("criteria") or not all(isinstance(c, str) and c.strip() for c in ticket["criteria"]):
            fail(f'ticket {ticket["key"]!r} needs at least one acceptance criterion.')
        for blocker in ticket.setdefault("blocked_by", []):
            if blocker not in keys:
                fail(f'ticket {ticket["key"]!r} is blocked by unknown key {blocker!r}.')
            if blocker == ticket["key"]:
                fail(f'ticket {ticket["key"]!r} blocks itself.')
    if len(set(keys)) != len(keys):
        fail("ticket keys must be unique.")
    return slug(str(data.get("feature") or path.stem)), ordered(tickets)


def ordered(tickets: list[dict]) -> list[dict]:
    """Blockers first, otherwise in the order given."""
    done: list[dict] = []
    placed: set[str] = set()
    waiting = list(tickets)
    while waiting:
        ready = [t for t in waiting if all(b in placed for b in t["blocked_by"])]
        if not ready:
            fail("blocking edges form a cycle: " + ", ".join(t["key"] for t in waiting))
        for ticket in ready:
            done.append(ticket)
            placed.add(ticket["key"])
        waiting = [t for t in waiting if t["key"] not in placed]
    return done


def criteria(ticket: dict) -> str:
    return "\n".join(f"- [ ] {c.strip()}" for c in ticket["criteria"])


def publish_local(feature: str, tickets: list[dict], root: Path, dry: bool) -> dict[str, str]:
    folder = root / ".scratch" / feature / "issues"
    if folder.exists() and any(folder.iterdir()):
        fail(f"{folder} already has tickets; pick another feature name or remove them first.")
    names: dict[str, str] = {}
    for number, ticket in enumerate(tickets, 1):
        names[ticket["key"]] = f"{number:02d}"
        blockers = ", ".join(f'{names[b]}: {next(t["title"] for t in tickets if t["key"] == b)}'
                             for b in ticket["blocked_by"]) or "None (can start immediately)"
        body = (f'# {number:02d}: {ticket["title"]}\n\n**What to build:** {ticket["what"].strip()}\n\n'
                f"**Blocked by:** {blockers}\n\n**Status:** ready\n\n**Owner:** unassigned\n\n"
                f"**Evidence:** none yet\n\n**Next:** claim when unblocked\n\n{criteria(ticket)}\n")
        target = folder / f'{number:02d}-{slug(ticket["title"])}.md'
        names[ticket["key"]] = f"{number:02d}"
        if not dry:
            folder.mkdir(parents=True, exist_ok=True)
            target.write_text(body, encoding="utf-8", newline="\n")
        print(f'{ticket["key"]} -> {target}')
    return names


def gh(args: list[str]) -> str:
    run = subprocess.run(["gh", *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if run.returncode != 0:
        raise RuntimeError(run.stderr.strip() or run.stdout.strip())
    return run.stdout.strip()


def publish_github(tickets: list[dict], repo: str, labels: list[str], parent: int | None, dry: bool) -> dict[str, str]:
    numbers: dict[str, str] = {}
    for position, ticket in enumerate(tickets, 1):
        blockers = "\n".join(f"- #{numbers[b]}" for b in ticket["blocked_by"]) or "- None (can start immediately)"
        body = (f"## Parent\n\n#{parent}\n\n" if parent else "") + (
            f'## What to build\n\n{ticket["what"].strip()}\n\n## Acceptance criteria\n\n{criteria(ticket)}\n\n'
            f"## Blocked by\n\n{blockers}\n\n## Status\n\n{STATUS}\n")
        if dry:
            numbers[ticket["key"]] = f"new{position}"
            print(f'{ticket["key"]} -> would create "{ticket["title"]}" in {repo}, blocked by: '
                  + (", ".join("#" + numbers[b] for b in ticket["blocked_by"]) or "none"))
            continue
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8", newline="\n") as handle:
            handle.write(body)
        try:
            command = ["issue", "create", "--repo", repo, "--title", ticket["title"], "--body-file", handle.name]
            for label in labels:
                command += ["--label", label]
            url = gh(command)
        except RuntimeError as error:
            made = ", ".join(f"{k} #{n}" for k, n in numbers.items()) or "none"
            fail(f'creating {ticket["key"]!r} failed: {error}\nAlready created: {made}. Do not rerun the whole file.')
        finally:
            Path(handle.name).unlink(missing_ok=True)
        numbers[ticket["key"]] = url.rstrip("/").rsplit("/", 1)[-1]
        print(f'{ticket["key"]} -> #{numbers[ticket["key"]]} {url}')
        if parent:
            try:
                issue_id = gh(["api", f"repos/{repo}/issues/{numbers[ticket['key']]}", "--jq", ".id"])
                gh(["api", "-X", "POST", f"repos/{repo}/issues/{parent}/sub_issues", "-F", f"sub_issue_id={issue_id}"])
            except RuntimeError as error:
                print(f"  note: not linked as a sub-issue of #{parent} ({error}); the Parent section still names it.",
                      file=sys.stderr)
    return numbers


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description="Publish tickets to local files or GitHub issues.")
    parser.add_argument("file")
    where = parser.add_mutually_exclusive_group(required=True)
    where.add_argument("--local", nargs="?", const=".", metavar="ROOT", help="repo root for .scratch/ (default: cwd)")
    where.add_argument("--github", metavar="OWNER/REPO")
    parser.add_argument("--label", action="append", default=[], help="GitHub label (repeatable)")
    parser.add_argument("--parent", type=int, help="GitHub issue the tickets belong under")
    parser.add_argument("--dry-run", action="store_true", help="show what would be published")
    args = parser.parse_args()

    feature, tickets = load(Path(args.file))
    if args.github:
        names = publish_github(tickets, args.github, args.label, args.parent, args.dry_run)
    else:
        if args.label or args.parent:
            fail("--label and --parent are for --github.")
        names = publish_local(feature, tickets, Path(args.local), args.dry_run)
    frontier = [t for t in tickets if not t["blocked_by"]]
    mark = "" if args.local is not None else "#"
    print("Frontier (can start now): " + ", ".join(f'{mark}{names[t["key"]]} {t["title"]}' for t in frontier))
    return 0


if __name__ == "__main__":
    sys.exit(main())
