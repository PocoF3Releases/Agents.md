# Claude Code on the Alioth workspace

Claude Opus 5.5 in Claude Code and GPT-6.2 Sol in Codex share the same Alioth
records. Follow the [shared agent guidance](../references/agent-guidance.md)
and use the [Claude entrypoint](../CLAUDE.md) for imports. The host observations
below are dated October 31, 2026. Verify the installed client and relevant tools
in the active WSL environment.

## Start in WSL

Open Ubuntu, then `cd ~/evo`. For Claude Desktop, select this WSL folder as the
project. For a separately installed Linux CLI:

```bash
cd ~/evo
claude --model claude-sonnet-5-5
# Or:
claude --model claude-opus-5-5
```

Check `claude --version` when the CLI is installed. Use `/model` or
`/status` to verify the actual model and provider. Claude Code settings,
provider support and account entitlement determine availability. For Opus
5.5 tasks, state the outcome, completion checks and authorization boundaries.
[Anthropic Opus 5.5 prompting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5).

On the October 31 host, local root settings selected `claude-sonnet-5-5` by default.
`/model claude-opus-5-5` switches a session. Do not impose a public model allowlist
or overwrite user/global authentication, provider, proxy or permissions. On this
host Claude Desktop's WSL remote service was present, but a standalone `claude`
was not on the Linux login PATH. Desktop access and CLI installation are separate.
If a CLI is wanted, follow the official Linux/WSL installation guide, install in
user scope, then verify its version and sign in interactively. Do not copy Codex
credentials or assume its MCP connectors are available in Claude.

## Instruction and skill discovery

- `~/evo/CLAUDE.md` imports the root AGENTS.md and `.workhub/CLAUDE.md`.
  Relative imports resolve from their containing file. `~/evo` is a Repo checkout,
  not one Git repository; keep instructions outside production component commits.
- The workhub CLAUDE.md imports shared rules and current routing. Reference
  checkout CLAUDE.md imports its own AGENTS.md. This also supports clients without
  native AGENTS.md discovery. Keep the case exactly `CLAUDE.md` on Linux.
- After resume/compaction, reread the resume skill and relevant topic; historical
  evidence is not proof of the currently installed image.
- `.claude/skills/` links existing resume/Leanrea skill directories rather than
  duplicating them. In the local Android workspace, AOSP/WSL and kernel skill
  links point to installed Codex skill bodies; use kernel guidance only for
  kernel work. External Windows plugin links are machine-specific and may need
  repair after a plugin update. Do not publish third-party skill copies.
- Component Git boundaries can hide the umbrella Codex router. Use a verified
  [component router](../templates/component-AGENTS.md) plus CLAUDE.md importing AGENTS.md.
  Detached/relocated worktrees need explicit source and workhub identities.
- Run `/context` and `/memory` in an authenticated Claude session to confirm loaded
  instructions; `/skills` confirms skill discovery. Static checks cannot certify
  client loading or model availability. External imports can require trust.

## Claude auto memory and history

Claude auto memory (`~/.claude/projects/<project>/memory/`) is local
to one machine/account: pointers, preferences and attribution only. Facts,
heads, tests and releases belong in workhub owners. `~/Agents.md` and
`~/evo/.workhub` are separate checkouts of the same remote. Use this task's owner;
compare scoped revisions before crossing copies. Recovery never implies a pull.

For earlier work search `INDEX.yaml`, V-* anchors and `evidence/`, then Git
(`git log -S '<term>'`, `git show <rev>:<path>`). The public baseline keeps the curated records. Read older verified backups
when a dated observation is missing from the maintained evidence.

Recreate a relocated checkout using the [root template](../templates/android-root-CLAUDE.md)
and [optional model settings](../templates/claude-settings.json), after confirming
`.workhub` exists and preserving any existing files. Optional shared home defaults follow
[continuity](continuity.md); this repository installs no home files or hooks. Shared skill links work in WSL; on native
Windows, enable Git symlink support or read the original skill files explicitly.

## Locations and ownership

Open the intended WSL checkout. The [workspaces map](source-workspaces.md) is
shared with Codex and owns active build paths, historical indexes, and stock
inputs. `~/evo/.repo/research` is private research. `~/alioth-r-oss` and
`~/mesa` are optional stock-kernel and graphics references. Check local
artifacts and host tools before assuming availability.
[Android tooling](android-tooling.md) · [Stock firmware](stock-firmware.md).

Set `additionalDirectories` or `--add-dir` only for inputs the task needs.
Use the relevant repository's rules when crossing a boundary and keep machine
paths and permissions in local settings.

## Build, search and evidence

Use [repository identities](../state/repositories.yaml) and `repo list` for actual
project-to-checkout mapping; inspect each project's status/remote before changes.
Use [subsystem map](../memory/alioth-subsystems.md) to route a task. Do not fetch all
legacy branches of references_code just to update documentation: fetch main with
`--filter=blob:none --no-tags`, preserving local edits.

Release workflow, only when requested:

```bash
cd ~/evo
. build/envsetup.sh
lunch lineage_alioth-cp2a-user
m installclean
m evolution
```

Development rebuilds omit installclean. Repo sync may use -j50; builds must not
inherit that count. Recent kernel verification used -j4, W=1 and KCFLAGS=-Werror;
select the current recorded command/toolchain rather than a generic system Clang.
Never weaken warnings, thermal protection or SELinux to claim acceptance.

Historical search, without rebuilding indexes:

```bash
cd ~/references_code
python3 tools/repoindex workspace files '*AudioFlinger*' --limit 5
python3 tools/repoindex workspace impl 'AudioFlinger::checkAttributionSourcePackage' --limit 3
```

Use both datasets by default, then bounded indexed source ranges. [Search guide](repoindex.md).
For an external library API gap, use Context7 only if actually configured in this
client, resolve once and reuse the ID/version. Otherwise consult official docs;
do not claim a connector or Codex plugin is installed in Claude.

Update the relevant workhub fact owner, keep translations separate from feature
commits, preserve upstream authorship and approved behavior. Record source, build
and runtime evidence separately. Shared commits from this Codex setup retain the
actual Codex attribution; future Claude contributions must not falsely claim that
identity. Run `python3 scripts/check.py` in the workhub; reference docs use their
own check, with no source scan/reindex. No Android build, reboot or flash is a
setup step.

## Official references

- [Claude project memory/imports](https://code.claude.com/docs/en/memory)
- [Model IDs and minimum client versions](https://code.claude.com/docs/en/model-config)
- [Project/user/local settings](https://code.claude.com/docs/en/settings)
- [Skills and directory links](https://code.claude.com/docs/en/skills)
- [Linux and WSL installation](https://code.claude.com/docs/en/setup)
