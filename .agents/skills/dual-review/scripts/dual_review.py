"""Run the same review prompt through two models in parallel with pi.

Each reviewer is a fresh `pi -p` process with only read, grep, find and ls, no session,
no AGENTS.md/CLAUDE.md, no skills, no extensions and no MCP: it sees the prompt, the
files in --cwd and the attached images, never the conversation that produced the work.

With --url (UI mode on a running app) each reviewer also gets bash, to drive its own
agent-browser session, limited to that URL's host; its screenshots go to DIR/<model>-shots/.
bash is not sandboxed: the prompt confines it to agent-browser, and --cwd should be a scratch dir.

usage: python dual_review.py --prompt FILE --out DIR [--cwd DIR] [--image FILE ...]
                             [--url URL] [--model PROVIDER/ID ...] [--timeout SEC]
--model may be given twice; default: openai-codex/gpt-6.2-sol and anthropic/claude-opus-5-5.
Writes DIR/<model>.md (the review) and DIR/<model>.log (stderr) per reviewer.
Exit 0: every review written. Exit 1: at least one reviewer failed (see its log).
"""

import argparse
import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlsplit

DEFAULT_MODELS = ["openai-codex/gpt-6.2-sol", "anthropic/claude-opus-5-5"]

BROWSER_NOTE = """## Browser

Open the app yourself and use it as a first-time user would: {url}
Drive it only with the `agent-browser` CLI through bash; run `agent-browser skills get core` first
if you do not know it. Your session and allowed domain are already set: do not pass --session,
--profile or --allowed-domains, and use bash for nothing else. Set the viewport for each width you
check (`agent-browser set viewport <w> <h>`), reach states by using the app (click, type, Tab,
resize), and read `agent-browser console` and `agent-browser errors`. Save every screenshot you
cite in {shots} and name it in your findings.
"""


def slug(model):
    return re.sub(r"[^\w.-]+", "_", model)


def run(model, prompt_file, images, args):
    name = slug(model)
    review, log = args.out / f"{name}.md", args.out / f"{name}.log"
    review.unlink(missing_ok=True)
    env, tools, attach = os.environ.copy(), "read,grep,find,ls", [prompt_file, *images]
    if args.url:
        shots = args.out / f"{name}-shots"
        shots.mkdir(exist_ok=True)
        env.pop("AGENT_BROWSER_PROFILE", None)
        env.update(AGENT_BROWSER_SESSION=f"dual_review_{os.getpid()}_{re.sub(r'[^A-Za-z0-9]+', '_', model)}",
                   AGENT_BROWSER_ALLOWED_DOMAINS=args.host, AGENT_BROWSER_CONTENT_BOUNDARIES="1")
        tools += ",bash"
        note = args.out / f"{name}-browser.md"
        note.write_text(BROWSER_NOTE.format(url=args.url, shots=shots), encoding="utf-8")
        attach.append(note)
    cmd = [shutil.which("pi") or "pi", "-p", "--model", model, "--tools", tools,
           "--no-session", "--no-context-files", "--no-skills", "--no-extensions", "--no-mcp",
           "--no-prompt-templates", "--no-approve", *[f"@{p}" for p in attach],
           "Follow the attached review instructions."]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                           cwd=args.cwd, timeout=args.timeout, stdin=subprocess.DEVNULL, env=env)
    except subprocess.TimeoutExpired:
        log.write_text(f"timed out after {args.timeout}s\n", encoding="utf-8")
        return model, None
    except OSError as e:
        log.write_text(f"could not start pi: {e}\n", encoding="utf-8")
        return model, None
    finally:
        if args.url:
            subprocess.run([shutil.which("agent-browser") or "agent-browser", "close"], env=env,
                           capture_output=True, stdin=subprocess.DEVNULL, timeout=60)
    log.write_text(r.stderr, encoding="utf-8")
    if r.returncode != 0 or not r.stdout.strip():
        return model, None
    review.write_text(r.stdout, encoding="utf-8")
    return model, review


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prompt", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--cwd", type=Path, default=Path.cwd())
    ap.add_argument("--image", type=Path, action="append", default=[])
    ap.add_argument("--url")
    ap.add_argument("--model", action="append", default=[])
    ap.add_argument("--timeout", type=int, default=1800)
    args = ap.parse_args()

    models = args.model or DEFAULT_MODELS
    if len(set(models)) < 2:
        sys.exit("give two different models")
    args.host = urlsplit(args.url).hostname if args.url else None
    if args.url and not args.host:
        sys.exit(f"not a URL: {args.url}")
    if args.url and not shutil.which("agent-browser"):
        sys.exit("--url needs the agent-browser CLI on PATH")
    args.cwd = args.cwd.resolve()
    args.out = args.out.resolve()
    args.out.mkdir(parents=True, exist_ok=True)
    prompt_file = args.prompt.resolve()
    images = [p.resolve() for p in args.image]
    missing = [str(p) for p in [prompt_file, *images] if not p.is_file()]
    if missing:
        sys.exit(f"not found: {', '.join(missing)}")

    with ThreadPoolExecutor(len(models)) as pool:
        results = list(pool.map(lambda m: run(m, prompt_file, images, args), models))

    for model, review in results:
        print(f"{model}: ok  {review}" if review else f"{model}: FAILED  {args.out / (slug(model) + '.log')}")
    sys.exit(0 if all(review for _, review in results) else 1)


if __name__ == "__main__":
    main()
