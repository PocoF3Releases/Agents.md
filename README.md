# Alioth development workhub

![Live Alioth source, comparison inputs, and the shared workhub](.github/assets/workhub-hero.svg)

## Start a new chat

```text
Use https://github.com/PocoF3Releases/Agents.md as project context.
Read AGENTS.md and CURRENT_STATE.md, then only the relevant topic.
Goal: <result>. Context: <paths/errors>. Constraints: <limits>.
Done when: <behavior/artifact/checks>. Distinguish saved evidence from new checks.
```

[Rules](AGENTS.md) → [Current state and topics](CURRENT_STATE.md) → relevant record.
Fetch linked content when needed; links do not preload documents or grant access.
Use the [shared workflow](references/agent-guidance.md) with GPT-6.2 Sol in
Codex or Claude Opus 5.6 in Claude Code. For Claude, use the thin
[CLAUDE.md](CLAUDE.md) entrypoint and [WSL setup](operations/claude-code.md).
See [first-chat setup](operations/first-chat.md) for the optional AOSP skill.

## Where information lives

![The topic index routes readers to guidance, technical decisions, and evidence owners](.github/assets/knowledge-map.svg)

## Visual maps

[Folder directory, editable tables, and standalone SVGs](MAPS.md)

| Area | Guides with maps |
| --- | --- |
| Workspaces and references | [Android source](operations/source-workspaces.md) · [Reference indexes](operations/repoindex.md) · [Stock firmware](operations/stock-firmware.md) · [Artifact comparison](operations/alioth-reverse-engineering.md) |
| Build and recovery | [Native recovery](operations/framework-manifest.md) · [Alioth PBRP](memory/pbrp-recovery.md) · [Validation](state/validation.md) |
| Project history | [Timeline](memory/project-history.md) · [Retained decisions](memory/final-investigations.md) |
| Device subsystems | [XiaomiParts](memory/xiaomiparts-device-ux.md) · [Audio](memory/dolby-audio.md) · [Haptics](memory/haptics.md) · [Camera](memory/miuicamera.md) · [Graphics](memory/gaming-graphics.md) · [Kernel and platform](memory/kernel-frameworks.md) |
| Build, install and test | [On the phone](operations/device-testing.md) |
| Tools and handoff | [Android tools and host](operations/android-tooling.md) · [Windows reinstall](operations/workstation-recovery.md) · [Continuity](operations/continuity.md) |
| Maintain the workhub | [Edit topics and verify changes](operations/maintenance.md) |

## Retrieve only the needed topic

```bash
python3 scripts/context.py --list
python3 scripts/context.py --search 'gesture vibration'
python3 scripts/context.py --search operations/host-tooling.md
python3 scripts/context.py haptics --list-sections
python3 scripts/context.py guidance --section 'Task contract' --max-bytes 2200
python3 scripts/context.py --search 'miui/out'
python3 scripts/context.py audio --section 'Retained UI behavior' --max-bytes 4000
python3 scripts/check.py
```

Requires Python 3.10+ and PyYAML 6.x. Retrieval is local; no network/model/device
calls. GitHub-only readers follow the links. See [maintenance](operations/maintenance.md),
[shared agent guidance](references/agent-guidance.md) and [retrieval checks](references/cold-start-checks.md).
The repo changes no client/model/account-memory settings and runs no GitHub Actions.
