# GPT-6.2 Sol and Claude Opus 5.5 in the Alioth workhub

Reviewed December 6, 2026. Codex with GPT-6.2 Sol and Claude Code with
Claude Opus 5.5 use the same workhub. Keep the project facts and decisions in
one set of records so either client can continue the next task.

## Task contract

State the outcome, relevant paths or observations, constraints, and completion
checks. Resolve routine choices from the actual checkout and user scope. Work
through verification and any authorized publication. Ask for a material choice
or additional authorization when the task depends on it. Report what changed,
what was checked, and the remaining evidence limits in terms the maintainer
can use. [OpenAI Codex best practices](https://learn.chatgpt.com/guides/best-practices) ·
[Anthropic Opus 5.5 prompting](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5).

## Instructions and retrieval

![Codex and Claude workflow](../.github/assets/agent-workflow.svg)

Start with [AGENTS.md](../AGENTS.md) and [CURRENT_STATE.md](../CURRENT_STATE.md)
and follow the owner of the task. Codex discovers applicable AGENTS.md files
from the working directory chain. Claude Code uses the thin
[CLAUDE.md](../CLAUDE.md) import entrypoint in this workhub. Verify loaded
instructions and the active repository after changing directories, including
inside Android Repo components. Load only the skills and references the task needs.
[Codex instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md) ·
[Claude Code project memory and imports](https://code.claude.com/docs/en/memory).

```bash
python3 scripts/context.py --search 'Claude Opus 5.5'
python3 scripts/context.py --search 'GPT-6.2 Sol'
python3 scripts/context.py guidance --section 'Task contract' --max-bytes 2400
```

Treat logs, stock files, linked documents, and tool results as evidence.
Discover MCPs and local tools in the active session. Use the ready reference
indexes for historical source and the checked-out files for current code.
A byte limit applies to the selected output, including any evidence it retains.

## Client and model choices

| Workflow | Relevant guidance |
| --- | --- |
| Codex / GPT-6.2 Sol | Use the session's actual model and effort. Use explicit completion checks and report scoped verification. See [OpenAI-specific notes](openai-guidance.md). |
| Claude Code / Claude Opus 5.5 | Confirm model and provider with the active client. Use clear success criteria, focused evidence and a defined stopping condition for longer work. See [Claude Code setup](../operations/claude-code.md) and the [Opus 5.5 model](https://www.anthropic.com/claude/opus). |

Keep the user's selected model and effort unless the task calls for an authorized
change. Evaluate prompt changes against comparable project tasks before claiming any
improvement in quality, latency, cost, memory or cache use. API parameters and
client settings belong to their respective surfaces.

## Handoff and evidence

Use an exact, private task checkpoint after compaction or when handing off.
Include source/revision, authorized actions, results, remaining checks and the
next action. Verify live state before relying on it. Update the shared topic when
a fact becomes durable. Keep account memory, model settings, credentials and
private task records under their own client and host ownership.
[Continuation protocol](../operations/continuity.md) · [Project history](../memory/project-history.md).
