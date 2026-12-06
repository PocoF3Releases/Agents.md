# OpenAI-specific Codex and GPT-6.2 Sol notes

Use the [shared agent guidance](agent-guidance.md) for the project workflow.
This page records the distinctions that apply to Codex and an OpenAI API
integration. Sources reviewed December 6, 2026.

## Codex

Verify which AGENTS.md files and skills are loaded at the actual working
directory. Keep project rules short, put component details in their owners,
and use the bounded context helper for mutable evidence. Confirm the model,
effort and tools in the current session before reporting their availability.
[Codex instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md) ·
[Codex skills](https://learn.chatgpt.com/docs/build-skills).

## OpenAI API

Use the Responses API for tool calling with GPT-6.2 Sol. The GPT-6.2 migration
guide recommends starting a new API integration at medium reasoning effort.
Sol requires an effort above `none`. Preserve the ordered reusable prompt
prefix when designing prompt caching and use the actual API measurements for
cost and latency claims. Codex manages its own session and settings.
[GPT-6.2 guidance](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.2-sol) ·
[Prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching).
