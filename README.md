# POCO F3 (alioth) development notes

What we learned while building Android 17 for the POCO F3, Redmi K40 and Mi 11X (alioth): how each part of the phone works, what was tried, what was checked and what is still open. It is written for people and for AI agents.

[Hardware](memory/hardware-reference.md) · [Project history](memory/project-history.md) · [Build guide](https://github.com/PocoF3Releases) · [Telegram](https://t.me/PocoF3_Updates)

![Live Alioth source, comparison inputs, and the shared workhub](.github/assets/workhub-hero.svg)

## Find your topic

| You are interested in | Read |
| --- | --- |
| The state of the project | [Current state](CURRENT_STATE.md) · [Validation](state/validation.md) · [Releases](state/releases.md) |
| Camera | [Xiaomi Camera](memory/miuicamera.md) |
| Sound and vibration | [Dolby, MiSound and codecs](memory/dolby-audio.md) · [Haptics](memory/haptics.md) |
| Screen, games and heat | [Graphics](memory/gaming-graphics.md) · [XiaomiParts, touch and thermal](memory/xiaomiparts-device-ux.md) |
| Kernel and Android platform | [Kernel and frameworks](memory/kernel-frameworks.md) |
| Recovery | [Optional touch recovery](memory/evox-recovery.md) |
| Why something was done, or dropped | [Decisions](memory/final-investigations.md) · [Dated evidence](evidence/README.md) |

Evidence belongs to the build it was recorded on. A source change, a finished build and a test on the phone are different things, and the notes keep them apart.

## Start a new chat

For Codex, Claude Code or another agent, paste this and fill in the last lines:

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
| Build, install and test | [On the phone](operations/device-testing.md) |
| Tools and handoff | [Android tools and host](operations/android-tooling.md) · [Windows reinstall](operations/workstation-recovery.md) · [Continuity](operations/continuity.md) |
| Maintain the workhub | [Edit topics and verify changes](operations/maintenance.md) |

## Retrieve only the needed topic

```bash
python3 scripts/context.py --list
python3 scripts/context.py --search 'gesture vibration'
python3 scripts/context.py haptics --list-sections
python3 scripts/context.py guidance --section 'Task contract' --max-bytes 2200
python3 scripts/context.py audio --section 'Retained UI behavior' --max-bytes 4000
python3 scripts/check.py
```

Requires Python 3.10+ and PyYAML 6.x. Retrieval is local; no network/model/device
calls. GitHub-only readers follow the links. See [maintenance](operations/maintenance.md),
[shared agent guidance](references/agent-guidance.md) and [retrieval checks](references/cold-start-checks.md).
The repo changes no client/model/account-memory settings and runs no GitHub Actions.
