# Current state

**December 21, 2026.** The [resync](evidence/source-refresh-20261221.md) rebased
four forks and fixed torch and Dolby defects. No ROM has these tips. The older
December 19 ROM boots; features untested.
[Build and WFD fix](evidence/reference-review-20261221.md).
[Device evidence](evidence/daybreak-20261205.md#rom-device-check-december-6-rebuild)
scopes the checks on the installed December 6 ROM.

The live checkout uses optional enhanced recovery patches. The published ROM
branches support stock recovery. Enhanced recovery PIN and local ZIP checks are
dated. Password and Weaver on that recovery remain unverified.
[Recovery workflow](operations/framework-manifest.md#recovery-overlay).

The release record owns published and candidate builds. The November 28 signed
OTA has its own source and artifact evidence. [Releases](state/releases.md) ·
[November 28 build](evidence/source-refresh-20261128.md).

| Task | Owner |
| --- | --- |
| Effective build sources and publication | [Workspace map](operations/source-workspaces.md) · [Refs](state/repositories.yaml) |
| Build and device acceptance | [Validation](state/validation.md) |
| Native recovery | [Recovery](memory/evox-recovery.md) |
| XiaomiParts, touch, thermal, sensors | [Device UX](memory/xiaomiparts-device-ux.md) |
| Dolby, MiSound, codecs | [Audio](memory/dolby-audio.md) |
| Haptics | [Vibrator](memory/haptics.md) |
| Camera | [Finalized camera](memory/miuicamera.md) |
| Kernel, rootdir | [Platform](memory/kernel-frameworks.md) |
| GPU, display, games | [Graphics](memory/gaming-graphics.md) |
| Historical source and stock firmware | [Ready indexes](operations/repoindex.md) · [Stock extraction](operations/stock-firmware.md) |
| Project history and agent guidance | [History](memory/project-history.md) · [Codex and Claude](references/agent-guidance.md) |
| Resume, host setup, knowledge | [Continuity](operations/continuity.md) · [Host restore](operations/workstation-recovery.md) · [Maintenance](operations/maintenance.md) |

Find additional topics in [INDEX.yaml](INDEX.yaml) and [visual maps](README.md#visual-maps).
