# GPT-6.2 Sol in the Alioth workhub

Sources reviewed on December 6, 2026. This page applies OpenAI guidance to
Codex work on Alioth and records the relevant API distinctions.

## Task contract

Give Codex the desired result, relevant source paths or observed behavior,
constraints, and how to tell when the work is done. Use the current checkout
and the owner records to resolve routine details. Carry authorized work
through the applicable checks and publication. Ask when a material choice
or new authorization is needed. Report the result, verification, and limits.
[Codex best practices](https://learn.chatgpt.com/guides/best-practices) ·
[GPT-6.2 prompting guidance](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.2-sol#prompting-best-practices).

For Android changes, preserve supported callers and source provenance. Select
checks that cover the changed behavior. Reuse passing results if the inputs and
acceptance criteria still apply. Tie build and device claims to exact artifacts.

## Instructions and retrieval

Put durable project conventions in AGENTS.md. Use current-state and topic
links for changing evidence. Read component-local rules at the actual working
directory. Clients can discover instructions differently, so verify the chain
when running from an Android Repo component.
[Codex AGENTS.md guidance](https://learn.chatgpt.com/docs/agent-configuration/agents-md).

Keep skill triggers specific. Load the skill and its relevant references when
the task needs them. Confirm tool availability in the active session before
relying on an MCP, index, browser, or device. Apply external material as source
evidence within the user's scope.
[Codex skills](https://learn.chatgpt.com/docs/build-skills).

```bash
python3 scripts/context.py --search 'GPT-6.2 Sol'
python3 scripts/context.py guidance --list-sections
python3 scripts/context.py guidance --section 'Task contract' --max-bytes 2200
```

The helper preserves the topic introduction, section hierarchy and relevant
source bindings. It reports content bytes and rejects an oversize bundle
before emitting it. Use a smaller excerpt or expand it when evidence requires
more context. [Retrieval checks](cold-start-checks.md).

## Model and effort

GPT-6.2 Sol is OpenAI's general coding and agent model. Codex model and effort
come from the active client and session. Use the user's selected settings and
decide whether higher effort is warranted with representative work. API
recommendations apply when building an API integration. OpenAI recommends
starting a new GPT-6.2 API integration at medium effort. Sol requires an effort
above `none` and the Responses API for tool calling.
[GPT-6.2 Sol model](https://developers.openai.com/api/docs/models/gpt-6.2-sol) ·
[GPT-6.2 migration](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.2-sol).

Responses API reuse depends on the ordered prompt prefix and client-managed
conversation state. Our workhub uses stable, short entrypoints and retrieves
mutable details on demand. Measure actual cache hits, token use, latency, and
task success in the intended client before attributing any runtime gain.
[Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching).

## Continuation

Recover the exact private task record, source identities, completed checks,
remaining work, and applicable authorization. Compare the checkpoint to live
state before resuming. [Continuation protocol](../operations/continuity.md).
