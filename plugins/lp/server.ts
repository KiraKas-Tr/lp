// bb-plugin-lp — `bb lp` spawns LP Peers as child threads of the calling Lead
// thread and messages them, so agents never hand-assemble the flags in
// orchestration/roles/lead.md.
import { readFile } from "node:fs/promises";
import { isAbsolute, resolve } from "node:path";
import type { BbPluginApi, PluginCliContext } from "@get-bb/plugin-sdk";

// Peer model flag -> provider and that provider's model id.
// `devin/<id>` runs on provider devin; other model ids run on pi.
function resolvePeerModel(requested: string): { providerId: string; model: string } {
  if (requested.startsWith("devin/")) {
    const model = requested.slice("devin/".length);
    if (model.trim() === "") throw new UsageError(`Invalid Peer model id: ${requested}`);
    return { providerId: "devin", model };
  }
  return { providerId: "pi", model: requested };
}

const HEARTBEAT_DEFAULT_HOURS = 8;
const HEARTBEAT_KEY = "heartbeat:";
type Heartbeat = { everyMinutes: number; nextAt: number; until: number };

const HEARTBEAT_PROMPT =
  "[LP heartbeat] Read the latest output and issue of every running Peer and redirect any drift now. If all is on track, end this turn without a reply. Run `bb lp heartbeat off` when no Peer is running.";

const USAGE = `Usage:
  bb lp peer --brief <file> --title <title> [--model <id>] [--effort <level>] [--speed <id>] [--env <env-id|dir> | --worktree --project <id>]
  bb lp tell <thread-id> (--file <path> | <message...>) [--steer]
  bb lp heartbeat (--every <minutes> [--hours <n>] | off)

The brief must start with "Role: Peer". Peers run as children of the calling Lead thread and wake
you after every turn. Omit --model to use the project default. Without --env the child uses your
environment; --worktree needs --project <target repo's BB project id>.
tell queues behind an active turn; --steer joins it instead.
Peers do not spawn Peers or run a heartbeat.
--effort is the reasoning level and --speed the speed option the Peer model lists (bb provider models).
heartbeat wakes the calling Lead every <minutes> while it is idle, for
<n> hours (default ${HEARTBEAT_DEFAULT_HOURS}) or until off or the thread is archived.`;

class UsageError extends Error {}

type Command = "peer" | "tell" | "heartbeat";
type Flags = { positional: string[]; values: Map<string, string>; switches: Set<string> };

const ALLOWED: Record<Command, { values: string[]; switches: string[] }> = {
  peer: { values: ["model", "brief", "title", "env", "project", "effort", "speed"], switches: ["worktree", "help"] },
  tell: { values: ["file"], switches: ["steer", "help"] },
  heartbeat: { values: ["every", "hours"], switches: ["help"] },
};

function positiveNumber(flags: Flags, name: string, fallback?: number): number {
  const raw = flags.values.get(name);
  if (raw === undefined && fallback !== undefined) return fallback;
  const value = Number(raw);
  if (raw === undefined || !Number.isFinite(value) || value <= 0) throw new UsageError(`--${name} needs a positive number.`);
  return value;
}

function parseArgs(command: Command, argv: string[]): Flags {
  const allowed = ALLOWED[command];
  const flags: Flags = { positional: [], values: new Map(), switches: new Set() };
  for (let i = 0; i < argv.length; i++) {
    const arg = argv[i]!;
    if (!arg.startsWith("--")) {
      flags.positional.push(arg);
      continue;
    }
    const name = arg.slice(2);
    if (allowed.switches.includes(name)) {
      flags.switches.add(name);
    } else if (allowed.values.includes(name)) {
      const value = argv[++i];
      if (value === undefined || value.trim() === "" || value.startsWith("--")) {
        throw new UsageError(`--${name} needs a value.`);
      }
      flags.values.set(name, value);
    } else {
      throw new UsageError(`Unknown flag for ${command}: ${arg}`);
    }
  }
  return flags;
}

function required(flags: Flags, name: string): string {
  const value = flags.values.get(name);
  if (value === undefined || value.trim() === "") throw new UsageError(`--${name} is required.`);
  return value;
}

function callerThread(ctx: PluginCliContext): string {
  if (!ctx.threadId) throw new UsageError("Run bb lp from an agent thread: the child is parented to it.");
  return ctx.threadId;
}

/** Resolves a path the way the caller's shell would. */
function callerPath(path: string, ctx: PluginCliContext): string {
  if (ctx.cwd) return resolve(ctx.cwd, path);
  if (!isAbsolute(path)) throw new UsageError(`Pass an absolute path: ${path}`);
  return path;
}

function samePath(a: string, b: string): boolean {
  const norm = (p: string) => {
    const r = resolve(p).replace(/[\\/]+$/, "");
    return process.platform === "win32" ? r.toLowerCase() : r;
  };
  return norm(a) === norm(b);
}

async function readText(path: string, ctx: PluginCliContext): Promise<string> {
  const full = callerPath(path, ctx);
  let text: string;
  try {
    text = await readFile(full, "utf8");
  } catch (error) {
    throw new UsageError(`Cannot read ${full}: ${(error as NodeJS.ErrnoException).code ?? error}`);
  }
  text = text.replace(/^\uFEFF/, "");
  if (text.trim() === "") throw new UsageError(`${full} is empty.`);
  return text;
}

/** Checks the Peer brief header (templates/brief.md). */
function checkPeerBrief(brief: string): void {
  const firstLine = brief.split(/\r?\n/)[0]?.trim();
  if (firstLine !== "Role: Peer") {
    throw new UsageError('The brief\'s first line must be "Role: Peer".');
  }
}

export default async function plugin(bb: BbPluginApi) {
  async function environmentFor(flags: Flags, callerId: string, ctx: PluginCliContext) {
    const env = flags.values.get("env");
    const project = flags.values.get("project");
    if (flags.switches.has("worktree") && env !== undefined) throw new UsageError("Use --env or --worktree, not both.");
    if (flags.switches.has("worktree") && project === undefined) {
      throw new UsageError("--worktree needs --project <target repo's BB project id>.");
    }
    if (!flags.switches.has("worktree") && project !== undefined) throw new UsageError("--project is only for --worktree.");
    if (env !== undefined && /^env_[^\\/]+$/.test(env)) {
      const found = await bb.sdk.environments.get({ environmentId: env });
      return { projectId: found.projectId, environment: { type: "reuse" as const, environmentId: env } };
    }

    const caller = await bb.sdk.threads.get({ threadId: callerId });
    if (!caller.environmentId) throw new UsageError("Your thread has no environment; pass --env <env-id>.");
    if (env === undefined && project === undefined) {
      return {
        projectId: caller.projectId,
        environment: { type: "reuse" as const, environmentId: caller.environmentId },
      };
    }
    // New workspaces run on the caller's machine.
    const { hostId } = await bb.sdk.environments.get({ environmentId: caller.environmentId });
    if (project !== undefined) {
      const workspace = { type: "managed-worktree" as const, baseBranch: { kind: "default" as const } };
      return { projectId: project, environment: { type: "host" as const, hostId, workspace } };
    }
    const path = callerPath(env!, ctx);
    const owner = (await bb.sdk.projects.list()).find((p) =>
      p.sources.some((s) => s.hostId === hostId && samePath(s.path, path)),
    );
    const workspace = { type: "unmanaged" as const, path };
    return { projectId: owner?.id ?? caller.projectId, environment: { type: "host" as const, hostId, workspace } };
  }

  async function spawnPeer(flags: Flags, ctx: PluginCliContext) {
    if (flags.positional.length > 0) throw new UsageError(`Unexpected argument: ${flags.positional[0]}`);
    const parentThreadId = callerThread(ctx);
    const callerRole = (await bb.sdk.threads.getPluginMetadata({ threadId: parentThreadId })).role;
    if (callerRole === "Peer") throw new UsageError("Peers do not spawn Peers.");
    const requested = flags.values.get("model");
    const target = requested ? resolvePeerModel(requested) : null;
    const brief = await readText(required(flags, "brief"), ctx);
    checkPeerBrief(brief);
    const title = required(flags, "title");
    const { projectId, environment } = await environmentFor(flags, parentThreadId, ctx);
    const effort = flags.values.get("effort");
    const speed = flags.values.get("speed");

    const child = await bb.sdk.threads.spawn({
      projectId,
      environment,
      ...(target ? { providerId: target.providerId, model: target.model } : {}),
      ...(effort ? { reasoningLevel: effort } : {}),
      ...(speed ? { sessionOptions: { speed } } : {}),
      title,
      prompt: brief,
      parentThreadId,
      parentNotifications: "auto",
      senderThreadId: parentThreadId,
      pluginMetadata: { role: "Peer" },
    });
    const modelInfo = target ? `${target.providerId}, requested ${target.model}` : "project default";
    return `Spawned ${title}: ${child.id} (${modelInfo}).`;
  }

  async function tell(flags: Flags, ctx: PluginCliContext) {
    const [threadId, ...words] = flags.positional;
    if (!threadId) throw new UsageError("tell needs a thread id.");
    const file = flags.values.get("file");
    if (file !== undefined && words.length > 0) throw new UsageError("Pass --file or a message, not both.");
    const text = file !== undefined ? await readText(file, ctx) : words.join(" ");
    // `bb thread tell <id> -` once delivered a literal "-" and lost every message (ledger.md).
    if (text.trim() === "" || text.trim() === "-") {
      throw new UsageError("No message. Write it to a file and pass --file <path>; stdin is not read.");
    }
    const sender = callerThread(ctx);
    // Peers read messages as coming from their requester, not from another agent.
    const targetRole = (await bb.sdk.threads.getPluginMetadata({ threadId })).role;
    const fromRequester = targetRole === "Peer";
    const result = await bb.sdk.threads.send({
      threadId,
      input: [{ type: "text", text, mentions: [] }],
      mode: flags.switches.has("steer") ? "steer-if-active" : "queue-if-active",
      ...(fromRequester ? {} : { senderThreadId: sender }),
    });
    return `Message ${result.delivery} to ${threadId}.`;
  }

  async function heartbeat(flags: Flags, ctx: PluginCliContext) {
    const threadId = callerThread(ctx);
    const key = HEARTBEAT_KEY + threadId;
    const [word, ...extra] = flags.positional;
    if (word === "off" && extra.length === 0 && flags.values.size === 0) {
      await bb.storage.kv.delete(key);
      return "Heartbeat off.";
    }
    if (word !== undefined) throw new UsageError(`Unexpected argument: ${word}`);
    const { role } = await bb.sdk.threads.getPluginMetadata({ threadId });
    if (role === "Peer") throw new UsageError("Peers do not run a heartbeat.");
    const everyMinutes = Math.round(positiveNumber(flags, "every"));
    if (everyMinutes < 1) throw new UsageError("--every needs at least 1 minute.");
    const hours = positiveNumber(flags, "hours", HEARTBEAT_DEFAULT_HOURS);
    const now = Date.now();
    const row: Heartbeat = { everyMinutes, nextAt: now + everyMinutes * 60_000, until: now + hours * 3_600_000 };
    await bb.storage.kv.set(key, row);
    return `Heartbeat every ${everyMinutes} min for ${hours} h. Stop it with: bb lp heartbeat off`;
  }

  // A tick only wakes an idle thread: a busy one is already awake, and queueing would stack ticks.
  bb.background.schedule("lp-heartbeat", "* * * * *", async () => {
    for (const key of await bb.storage.kv.list(HEARTBEAT_KEY)) {
      try {
        const row = await bb.storage.kv.get<Heartbeat>(key);
        const threadId = key.slice(HEARTBEAT_KEY.length);
        const now = Date.now();
        const thread = await bb.sdk.threads.get({ threadId }).catch(() => null);
        if (!row || !thread || thread.archivedAt || thread.deletedAt || now >= row.until) {
          await bb.storage.kv.delete(key);
          continue;
        }
        if (now < row.nextAt) continue;
        await bb.storage.kv.set(key, { ...row, nextAt: now + row.everyMinutes * 60_000 });
        if (thread.status !== "idle") continue;
        await bb.sdk.threads.send({
          threadId,
          input: [{ type: "text", text: HEARTBEAT_PROMPT, mentions: [] }],
          mode: "queue-if-active",
        });
      } catch {
        // One failing thread must not block other scheduled heartbeats in the same tick.
      }
    }
  });

  bb.cli.register({
    name: "lp",
    summary: "Spawn LP Peers and message them",
    commands: [
      {
        name: "peer",
        summary: "Spawn a Peer as your child thread (Lead only)",
        usage: "bb lp peer --brief <file> --title <title> [--model <id>] [--effort <level>] [--speed <id>] [--env <env-id|dir> | --worktree --project <id>]",
      },
      {
        name: "tell",
        summary: "Message an LP thread (Lead or Peer)",
        usage: "bb lp tell <thread-id> (--file <path> | <message...>) [--steer]",
      },
      {
        name: "heartbeat",
        summary: "Wake yourself on a cadence while idle (Lead only)",
        usage: "bb lp heartbeat (--every <minutes> [--hours <n>] | off)",
      },
    ],
    async run(argv, ctx) {
      const [command, ...rest] = argv;
      try {
        if (command !== "peer" && command !== "tell" && command !== "heartbeat") {
          if (command === undefined || command === "help" || command === "--help") return { exitCode: 0, stdout: USAGE };
          return { exitCode: 1, stderr: `Unknown command: ${command}\n\n${USAGE}` };
        }
        const flags = parseArgs(command, rest);
        if (flags.switches.has("help")) return { exitCode: 0, stdout: USAGE };
        const stdout =
          command === "tell"
            ? await tell(flags, ctx)
            : command === "heartbeat"
              ? await heartbeat(flags, ctx)
              : await spawnPeer(flags, ctx);
        return { exitCode: 0, stdout };
      } catch (error) {
        const message = error instanceof Error ? error.message : String(error);
        return { exitCode: 1, stderr: error instanceof UsageError ? `${message}\n\n${USAGE}` : message };
      }
    },
  });
}
