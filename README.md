# Alioth development workhub

Portable context for **POCO F3 · Evolution X · Android 17**, shared
by coding assistants through GitHub or a local checkout.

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
Codex or Claude Opus 5.5 in Claude Code. For Claude, use the thin
[CLAUDE.md](CLAUDE.md) entrypoint and [WSL setup](operations/claude-code.md).
See [first-chat setup](operations/first-chat.md) for the optional AOSP skill.

## Where information lives

| Location | Owns |
| --- | --- |
| [memory/](memory/) | Technical behavior, decisions, symbols and limitations |
| [Source workspaces](operations/source-workspaces.md) · [Ref ledger](state/repositories.yaml) | Effective build inputs, ownership, public refs and local overlays |
| [Validation](state/validation.md) | Checked implementation, results and limits |
| [Releases](state/releases.md) | Published changes and next-build candidates |
| [operations/](operations/) | Recovery, tools, indexing, artwork and maintenance |
| [Evidence](evidence/README.md) | Dated, decisive diagnostics grouped by topic |
| [Implementation commits](state/implementation-commits.md) | Verified current source anchors |
| [Archive](archive/README.md) | Empty structure for future sanitized records |

Read the [project timeline](memory/project-history.md) and
[retained decisions](memory/final-investigations.md) for the history behind current behavior.

Historical source and firmware: [ready indexes](operations/repoindex.md) and
[stock HyperOS extraction](operations/stock-firmware.md).
Custom recovery: [Alioth PBRP](memory/pbrp-recovery.md).
Windows reinstall: [recover WSL/sources](operations/workstation-recovery.md),
then [tools](operations/host-tooling.md). Private dumps, keys, edits and research
outputs still need an offline backup.

## Retrieve only the needed topic

```bash
python3 scripts/context.py --list
python3 scripts/context.py --search 'gesture vibration'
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
