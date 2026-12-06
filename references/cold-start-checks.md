# Cold-start retrieval checks

These local checks verify routing and content. Model behavior and cost require
separate tests in the intended client.

## Representative tasks

| Fresh-chat request | Primary owner | Essential boundary |
| --- | --- | --- |
| Weak gesture vibration | Haptics | Stock RAM mappings and gains, synthesized primitives where specified, and separate device evidence |
| AC-4 or VNDK helper failure | Audio | 21-entry private OMX ABI and opted-in helper path; no blanket VNDK links |
| Camera 0.6x / 4K | Camera | Finalized, 4K ultrawide guarded; true ultrawide 60fps unproven |
| Windows reinstall / restore tools | Recovery → tools | Knowledge is portable; private dumps/keys/local edits need backup |
| Vulkan / Myron frame generation | Graphics | Experiments parked; hardware backend not a device-tree toggle |
| Proximity / touch / translations | Device UX | Actual supported controls and test scope, no general all-device claim |
| Upstream ownership / branch status | Source workspaces | Effective checkout, observed refs, overlays, and separate flashed evidence |
| Stock MiSound/TouchFeature in miui/out | Stock firmware | Exact OTA partition identity and binary comparison |
| GPT-6.2 Sol or Claude Opus 5.5 | Guidance | Shared task contract and client-specific startup/effort |
| Dated evidence for a past decision | Evidence index | Past result scope and current technical owner |
| Active source for a retained feature | Implementation commits | Verified ancestry and separate dated acceptance |
| `operations/host-tooling.md` | Host tooling | Exact guide paths take precedence over keyword hits |
| `vendor/xiaomi/camera/proprietary` | Camera | Descendant paths route to the recorded source owner |
| Standalone PBRP source | PBRP | Historical device-tree and patch links, with no active ROM refs selected |

`test_context.py` covers discovery, topic/source scoping, retained intro/nested
sections, byte-limit rejection without truncation, unknown topics and containment.
Validator fixtures cover malformed links/YAML/heads, archive integrity and sensitive
patterns. Technical truth still requires source/evidence review.

## Size contract

`INDEX.yaml` budgets startup/root/topic bytes; `scripts/validate_knowledge.py --json`
reports startup usage. Context JSON reports UTF-8 content bytes, excluding wrappers
and tool schemas; these are not exact model tokens.

Read more when needed to retain evidence/uncertainty and finish authorized work.
Measure model tokens/cost/quality with matched tasks in the actual client; fixture
results imply no performance percentage.

## Continuation boundaries

`scripts/check_continuity.py` checks the live Claude import graph and canonical
skill links without crossing this workhub. Disposable Git fixtures reject
force-added private task records, missing ignores, external/missing/cyclic
imports and broken/outside skill links. Ordinary ignored task files remain local.
See [continuity](../operations/continuity.md) for exact-task/checkout recovery.

These are host/file/index checks. Native client discovery must be checked in the
actual installed client from root and nested working directories. No fixture
proves forced-compaction recovery, model behavior, native conversation import,
account/model entitlement or browser/WSL permissions. No hooks are installed.
