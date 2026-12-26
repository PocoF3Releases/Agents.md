# Alioth development history

A living summary of how the Evolution X Android 17 integration reached its
current form. Start with [current state](../CURRENT_STATE.md) for active work.
Read the [source ledger](../state/repositories.yaml) for live revisions and the
[validation register](../state/validation.md) for the scope of dated checks.

## Milestones

![Project history map](../.github/assets/history-map.svg)

| Period | What changed | Where to continue reading |
| --- | --- | --- |
| September 2026 | Alioth and aliothin device integration established the product, camera, XiaomiParts, thermal/touch, Dolby/MiSound and platform behavior. September 23 is the historical Android 17 v12.2 publication baseline. | [Release record](../state/releases.md) · [Camera](miuicamera.md) · [Device UX](xiaomiparts-device-ux.md) |
| September 30–October 7 | The AW8697 driver and board configuration moved to the stock-backed arrangement. Standalone PBRP was published and tested against its recorded ROM. Later haptics work refined effects and primitives. | [Haptics](haptics.md) · [PBRP](pbrp-recovery.md) |
| October 9–14 | The source audit grouped the cumulative Alioth features. Native EvoX recovery then passed a production user build, secure sideload and bounded device checks. Native recovery became a separate route from PBRP. | [Source audit](../evidence/changelog-audit-20261009.md) · [Native recovery evidence](../evidence/evox-native-recovery-20261014.md) |
| October 20–November 4 | The v12.3 update series accumulated platform, device UX, audio and display work. Rejected graphics and display trials retained test conditions and limits. November 4 remains the maintainer-confirmed changelog baseline. | [Release history](../state/releases.md) · [Graphics decisions](gaming-graphics.md) · [Audio](dolby-audio.md) |
| November 12–22 | Scoped Parts and Dolby checks documented communication re-entry, route selection and retained UI behavior. Source history was reorganized by topic and stock parity was checked again. Those checks apply to their recorded inputs. | [Parts review](../evidence/parts-full-review-20261112.md) · [Dolby re-entry](../evidence/dolby-voip-reentry-20261112.md) · [Source history audit](../evidence/history-rework-20261122.md) |
| November 28–December 3 | Signing with the maintainer's release keys became the standard; a checkout without them silently uses test keys. The enhanced recovery became one repository with its own patch series. | [Signing keys](../operations/workstation-recovery.md) · [Recovery workflow](../operations/framework-manifest.md#recovery-overlay) |
| December 4–6 | Kernel and Android fixes went through scoped review and testing. The December 6 installed rebuild used the newer touch/unblank kernel, common Parts base and Xiaomi hardware branch. Its device check lists what was exercised and what remains host/build-only. | [Daybreak review and ROM check](../evidence/daybreak-20261205.md) · [Retained implementation](../state/implementation-commits.md) |
| December 11–22 | Two public updates. Camera portrait, macro and slow motion work, frame spikes were traced to refresh rate switching, and Evolution X merged six of our changes. | [Releases](../state/releases.md) · [Camera and USB](../evidence/camera-thermal-usb-20261222.md) · [Merged changes](../evidence/upstream-prs-20261222.md) |
| December 23–24 | The board schematic was compared with the device tree. Wi-Fi downloads got faster, the brightness range follows stock, protections got switches, 13 thermal profiles became five, and the touch rate claim was corrected. | [Hardware](hardware-reference.md) · [Wi-Fi](../evidence/wifi-speed-20261223.md) · [Controls](../evidence/user-controls-20261224.md) · [Full recheck](../evidence/full-recheck-20261224.md) |
| December 25 | All forks moved to Android 17 QPR2 (Evolution X 12.6) and now have one branch, `aosp-17`. The first QPR2 start on the phone followed on December 26, after the kernel got the BPF functions it needs. | [Current state](../CURRENT_STATE.md) · [Source ledger](../state/repositories.yaml) |

## Decisions that carry forward

- Native recovery lives in the live EvoX tree. Its optional integration patches
  have a separate source and acceptance trail from the historical PBRP release.
  [Recovery workflow](../operations/framework-manifest.md).
- Camera is finalized. Keep its accepted capabilities and guardrails in the
  camera owner. Changes in downstream source or stock references alone leave
  device acceptance scoped to its original test.
- AC-4 uses the opted-in legacy 32-bit OMX path. Dolby and MiSound control work
  keeps native ownership, stock transport and audible results distinguishable.
  [Audio](dolby-audio.md).
- The stock AW8697 bank and derived primitive handling live in the haptics owner.
  GPU driver and frame-generation trials remain parked with their reasons and
  evidence available. [Haptics](haptics.md) · [Graphics](gaming-graphics.md).
- Rebased patch IDs, built or installed artifacts, and user-confirmed releases
  are separate identities. A history rewrite may change the first while the
  evidence for the other two stays tied to its original revision.

## Keep this history current

Add a milestone when a decision, build, or validation result changes how the next
developer should work. Give it a date, the outcome, and links to the technical
owner and decisive evidence. Put exact branch tips in the [source ledger](../state/repositories.yaml),
reproducible observations in [evidence](../evidence/README.md), and build/device
acceptance in [validation](../state/validation.md). Update the affected topic
with the latest behavior. Keep superseded observations and their limits at the
date and revision where they were observed. See [maintenance](../operations/maintenance.md).
