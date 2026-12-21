# Maintain the workhub

![Topic edits and generated SVG previews converge on the local workhub check](../.github/assets/maintenance-flow.svg)

Use the [folder directory](../MAPS.md#where-workhub-information-lives) to find a
document or tool. The [Adreno audit](../scripts/adreno-audit/README.md) and
[hardware audit](../scripts/hardware-audit/README.md) have their own checks and
recorded scope. Run them when the corresponding Android investigation needs them.

## One owner per fact

| Information | Owner |
| --- | --- |
| Enduring rules | [AGENTS.md](../AGENTS.md) |
| Current state/routing | [CURRENT_STATE.md](../CURRENT_STATE.md) |
| Technical behavior/constraints | One [memory/](../memory/) topic |
| Refs/checkout divergence | [state/repositories.yaml](../state/repositories.yaml) |
| Acceptance scope | Stable `V-*` entry in [validation](../state/validation.md) |
| Published/candidate changes | [state/releases.md](../state/releases.md) |
| Decisive diagnostics | Linked [evidence](../evidence/) record |
| Discovery | [INDEX.yaml](../INDEX.yaml) |

Update owners, not session diaries. Link historical records rather than duplicating
technical explanations. Imported drafts/old next steps are not assignments.
Private per-chat continuation follows [this protocol](continuity.md); never add
its task records or raw chat histories to public Git.

Track heads only for PocoF3Releases and maintainer-owned sources/tools. Do not add
upstream dependencies or retired forks to the repository ledger. Keep necessary
integration evidence in its topic owner without an ongoing upstream head inventory.

## Maintain the visual maps

Update lookup details in [MAPS.md](../MAPS.md) and graph relationships in
[visual_map_graphs.py](../scripts/visual_map_graphs.py). Run
`python3 scripts/render_visual_maps.py` to regenerate the SVGs in
`.github/assets/`. Use plain relative previews in guides. At GitHub reading
width, check that branches leave separate points and that captions sit clear
of the connector strokes. The topic owner keeps the technical detail.

## Record a change

Keep observation date, repo/branch/source identity, failure/final behavior,
symbols/artifact hashes, validation and limits. Use [the template](../templates/record.md)
only for a separate handoff/complex finding. Retain useful rejected approaches
with reasons and replacements; remove obsolete active guidance.

Labels: `source-checked`, `build-tested`, `host-tested`, `device-tested`,
`user-confirmed`, `historical`, `unverified`. They can combine; none implies
another. Distinguish temporary deployment from packaged/flashed inclusion.
Rewritten-away commits are historical, not current targets; verify remote refs
before publication.
Resolve abbreviated commits within their owning repository, not across unrelated
object stores. Retain linked upstream patch bases when they are required for
replay; remove dropped feature IDs without relabeling historical tests as current.

For readers without PC access, provide public sources and sanitized evidence.
Local paths identify missing material, not access. Request only artifacts needed
for the task; copied notes do not synchronize account memory.

## Git and privacy

Preserve unrelated work and upstream authorship. Use a component-scoped subject,
factual body and actual validation. Fork-local assisted commits use
`Assisted-by: LLM - GPT-6.2 Sol` or `Assisted-by: LLM - Opus 5.6`, both when both
assisted. Existing `Opus 5.5` trailers stay on the commits it assisted. The [December 19 pass](../evidence/source-refresh-20261219.md#attribution-pass)
normalized earlier variants. Preserve verified historical
attribution in its original history or recovery copy.

Keep the disclosure in the final trailer block with no trailing spaces or blank
paragraphs; one terminal LF is conventional. Preserve human authors, dates,
co-authors, DCO sign-offs and other trailers. Do not list an LLM as a human
co-author or invent a human sign-off. Apply attribution changes only within the
authorized fork-local history. Resolve canonical upstream refs before rewriting;
every upstream ancestor keeps its original object ID and message, including
previously merged AI-assisted work. Validate each retained feature patch and
canonical ancestry separately. A source rebase changes the tested tree: preserve
historical build/device source identities rather than transferring acceptance
to the new base. Captured uname/build/version strings and raw log blocks
retain their observed bytes; commit-link aliases are separate from runtime
evidence. Untouched upstream imports keep their identity.
Audit older Codex/OpenAI/ChatGPT credit spellings as well as the current tag;
normalize only verified fork-local OpenAI credits, never blanket upstream history.
Other clients disclose their actual assistance rather than claiming this model.
The [November 13 migration](../evidence/assisted-by-migration-20261113.md) supersedes
the historical Codex co-author convention and GitHub co-author recognition check.
Follow requested commit/push scope and
verify the remote ref. Authorized history rewrites require a recovery copy and
explicit expected-head `--force-with-lease`; saved heads alone justify no rewrite.

Publish no credentials, keys, contact/payment data, device serials, environment
dumps or unrelated client-memory exports. Use `~/` paths. Retain public URLs and
proprietary-source references; keep raw dumps/videos/logs private and publish only
necessary sanitized excerpts with identity/scope. [Privacy boundary](../archive/PRIVACY.md).

## Internal agents

All assigned agents may use any relevant available skill within the current task.
Include the [skill routing guide](agent-skills.md) in each delegation; read matching
SKILL.md instructions and discover live tools. This grants no new subsystem work,
credentials or override of runtime controls. Keep shared edits/build/device ownership
explicit and completed lanes closed.

Use delegation when the task and active instructions call for it. Preserve
the selected model and effort unless the user or workflow sets a different
requirement. Respect the active client's concurrency limit and the project
ceiling of ten concurrent agents including the parent. Give each agent the
task scope, source revisions, evidence, ownership and completion checks.
[Shared agent guidance](../references/agent-guidance.md).

## Local checks

```bash
python3 scripts/check.py
# Structural diagnostics only:
python3 scripts/validate_knowledge.py --json
```

The full check covers public Markdown and YAML, including canonical skills and
tool READMEs, as well as SVG and archive integrity, disposable fixtures, and
Git whitespace. It runs locally. Fix failures and rerun the affected checks.

Use UTF-8 without BOM, LF, plain headings, matched fences, relative links, unique
YAML keys and quoted dates. Preserve stable anchors. Archive previous logs only when useful; the maintained
archive is currently an empty skeleton.
Format C/C++ with its own clang-format config, not Markdown/YAML.

Validation covers links/anchors, routing, archive integrity, repository identities,
common sensitive patterns and context budgets; it cannot certify external URLs,
technical truth, all secrets, runtime behavior or actual tokens. Optional:
[agent guidance](../references/agent-guidance.md), [retrieval checks](../references/cold-start-checks.md).
