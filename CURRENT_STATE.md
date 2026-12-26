# Current state

**December 26, 2026.** The sources moved to Android 17 QPR2: Evolution X 12.6, manifest `cnb-q2`, our
forks on `aosp-17`. It builds, starts and passed the first checks on the phone; the
open hand tests are in the [register](state/validation.md#v-qpr2). December 22 (QPR1) is the latest public build.
Only a release that reaches users gets a record, a Telegram post and a banner. [Releases](state/releases.md).

The live checkout has the optional recovery patches; the published branches use stock recovery.
Password and Weaver unlock are not verified. [Recovery workflow](operations/framework-manifest.md#recovery-overlay).

| Task | Owner |
| --- | --- |
| Effective build sources and publication | [Workspace map](operations/source-workspaces.md) · [Refs](state/repositories.yaml) |
| Build and device acceptance | [Validation](state/validation.md) |
| Build, install and test on the phone | [Guide](operations/device-testing.md) |
| Native recovery | [Recovery](memory/evox-recovery.md) |
| Hardware parts, wiring, unused hardware | [Hardware reference](memory/hardware-reference.md) |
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
