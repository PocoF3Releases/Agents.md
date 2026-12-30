# Current state

**December 29, 2026.** Base: [Synkaeon](https://github.com/Synkaeon) 1.0 (`cnb`), checkout `~/synkaeon`, signed with Synkaeon's
private keys in `vendor/synkaeon-priv/keys`: moving from an older release needs a data wipe. A full build runs on the phone.

Official device: device, vendor and kernel trees are in [Synkaeon-Devices](https://github.com/Synkaeon-Devices) (`cnb`, names end in
`-alioth`); PocoF3Releases `aosp-17` holds the same commits, so push both. `synkaeon.dependencies` fetches camera and patched HALs.
ROM-side forks are temporary and not fetched by it; what helps other phones goes to Synkaeon as pull requests.

The latest public release is Evolution X 12.6 (QPR2) from December 26; open hand tests are in the
[register](state/validation.md#v-qpr2). Only a release gets a record, a post and a banner. [Releases](state/releases.md).

The checkout has optional recovery patches; published branches use stock recovery. Password and Weaver
unlock are not verified. [Recovery workflow](operations/framework-manifest.md#recovery-overlay).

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
