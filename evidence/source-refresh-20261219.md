# December 19 Alioth source resync and publication

Synced the Evolution X Repo tree at manifest `201768f`, detached to its
revisions, and rebased every PocoF3Releases fork that was behind its upstream
base. Each fork was replayed with `scripts/rebase_fork.py`. Committer dates use
December 19 Kyiv time. Author identities, author dates and messages were
preserved before the attribution pass below. Each old tip was pushed as
`<branch>-pre-rebase-20261219` before the expected-head leased update. At the
maintainer's request those backup branches were deleted after publication; the
old tips remain as local `refs/backup/20261219/<branch>` refs in the
maintainer's checkouts. Labels: `source-checked`; the build graph is
`build-tested` (below). This record includes no device test or ROM build; a
[later December 19 build](reference-review-20261221.md#organization-and-build-state)
followed.

## Rebased forks

| Fork | New upstream base | Result | Review notes |
| --- | --- | --- | --- |
| device_xiaomi_sm8250-common `aosp-17` | LineageOS `lineage-24.0` `b097978d9fd9` | 191 replayed, then one follow-up | RCS kept beside the new IWLAN property; WFD rename adopted (below) |
| vendor_xiaomi_sm8250-common `aosp-17` | TheMuppets `lineage-24.0` `2d73e05494ac` | 24 replayed, then one follow-up | Our metadata regeneration is now upstream and dropped as empty |
| kernel_xiaomi_sm8250 `aosp-17` | LineageOS `lineage-20` `09e2ef5ec889` | 383 replayed | `BOOSTGROUPS_COUNT` takes upstream's 8, which still covers our NNAPI group; defconfig check matched |
| hardware_xiaomi `cnb` | LineageOS `lineage-24.0` `741149863a25` | 80 kept, 3 dropped | Upstream moved the RemoteButtons app core to `device/lineage/atv` |
| frameworks_av `cnb` | Evolution X `74c0fa45cc72` | 4 replayed | DAP/MiSound ownership patch adjusted beside new upstream effect changes |
| frameworks_base `cnb` | Evolution X `e3c83d55a0fd` | 6 replayed | `--old-base 986754b90657`: Evolution X rewrote `cnb` again |
| android_bootable_recovery `cnb` | Evolution X `c63f99d737d9` | 7 replayed, then the series refresh | `--old-base 7b91de6e4ca0`; upstream rewrote `cnb` |
| android_hardware_interfaces `cnb` | Evolution X `da5298bdf5ef` | 2 replayed | No overlapping files |

Device Alioth, vendor Alioth, the three SM8250 Qualcomm HALs, USB, tinycompress
and the camera device tree were already on their upstream tips. They were
republished only for the attribution pass.

### Resolved overlaps

- `minui/graphics_drm.cpp`: upstream `c0d862b4` prefers a fixed-rate mode over
  a VRR timing. Recovery now records `initial_mode` first, applies upstream's
  fixed-rate choice, then the `ro.recovery.ui.refresh_rate` request
  ([740d7de](https://github.com/PocoF3Releases/android_bootable_recovery/commit/740d7de4)).
- WFD: LineageOS `c1599f0` and TheMuppets `2d73e05` install the WFD binary as
  `/system_ext/bin/wfdservice`. The maintainer chose to adopt it. Our
  `wfdservice.rc` fixup no longer strips the `wfdservice` entry, and the vendor
  tree ships the stock script (`907def85`):
  [57996ee](https://github.com/PocoF3Releases/device_xiaomi_sm8250-common/commit/57996ee91cdfc7f9dc903e3fabafe153219ef698) ·
  [de9e7e7](https://github.com/PocoF3Releases/vendor_xiaomi_sm8250-common/commit/de9e7e71d2e9890349825cd9c8c4740ad1e7350e).
  WFD startup on Alioth is `unverified` on a device. The
  [December 21 trace](reference-review-20261221.md#wi-fi-display-startup) shows
  the rename is required on Kona.
- hardware/xiaomi RemoteButtons: three fork commits that changed only the
  removed app core (resource status strings, slice TTL, slice intent mapping)
  were dropped. The lint relaxation moved to the new `XiaomiRemoteButtons`
  module. The backup-exclusion commit keeps only its Dolby half. Outside
  `packages/RemoteButtons` the tree equals the old tip. Alioth does not build
  this TV app.

## Attribution pass

At the maintainer's request every fork-local `Assisted-by` trailer now reads
`Assisted-by: LLM - GPT-6.2 Sol` or `Assisted-by: LLM - Opus 5.5`. Formerly
these were GPT-6.1 Sol Max, GPT-6.2 Sol High, GPT-6.3 Astra, GPT Daybreak and
Opus 5.5 High. Commits that carried both keep both. The pass rewrote only
messages of commits above each upstream base: 276 messages across 16 forks,
plus the 31 recovery integration patches. Upstream commits, including
LineageOS commits with a bare `Assisted-by: LLM`, were not touched. A
per-commit check confirmed identical trees, authors and author dates, and
message differences limited to `Assisted-by` lines.

## Commit consolidation

A survival audit blamed each fork-local commit's added lines at the tip. On the
maintainer's request, groups of our own commits that implement one feature or
only patch an earlier fork commit were squashed. Third-party and upstream
imports keep their authorship even where later work overwrote them. Each group
was replayed with `git rebase -i` in a direction that applied without conflicts.
Members whose move conflicted in both directions stayed separate. Every
published tip tree is byte-identical to its pre-consolidation tip. Commits
outside the groups keep author, date, message and order. A merged commit keeps
the kept commit's or the earliest member's author date and lists its members
under `Combined changes` or `Also folds in`.

| Fork | Commits above base | Groups |
| --- | --- | --- |
| device_xiaomi_sm8250-common | 192 → 156 | Java XiaomiParts QPR fixes, legacy parts fixes into the Kotlin rewrite, DC Dimming/HBM, Evolution X overlays, camera, Dolby wiring, MiSound device and Parts, per-app profiles, refresh rate, host tests, modem cache |
| kernel_xiaomi_sm8250 | 383 → 369 | kgsl tracepoint reverts, ds28e16/fg-gen4 authentication, camera memory, camera sensor, goodix, USB PD, rmnet, DSP sizes, docs, battery data |
| hardware_xiaomi | 80 → 61 | Dolby follow-ups and host tests into the DAP backend, sensors, fingerprint, DSPVolumeSynchronizer, app manifests |

Members left separate because both moves conflicted: the overlay cleanup
`Keep only effective framework configuration`, `camera: Defer MiSys and
session metadata to the camera tree`, `audio: Complete the legacy Dolby DAP
integration` and `parts: Implement SeekBarPreference`.
No remote backup branch was kept. The pre-consolidation tips are local
`refs/backup/20261219-consolidate/<branch>` refs.

## Recovery overlay

Evolution X `a5b42a39` added AIDL defaults beside the `recovery_available`
hunk of `system/security`, so its series patch no longer applied. The
regenerated patch reproduces the previously hand-applied overlay tree exactly.
[23c2a2d](https://github.com/PocoF3Releases/android_bootable_recovery/commit/23c2a2d9363d74e344858dd2b9921f91ec726492)
refreshes it, normalizes the series trailers and updates all checksums.

The same Evolution X change makes `libkeystore2` link the Rust `libopenssl`. Its
recovery variant was missing, so the first `m -j8 nothing` failed in Soong
analysis. The series now also marks `libopenssl`, `libforeign_types` and
`libforeign_types_shared` recovery-available, adding `external/rust/crates/openssl`
as its 31st project. All 32 patches apply. The final preflight reports zero
pending, and `lineage_alioth-cp2a-user` `m -j8 nothing` completed in 16:30
(`build-tested` for the graph only).

## Superseded implementation anchors

The [implementation index](../state/implementation-commits.md) now links the
replayed commits. Earlier IDs stay in the local
`refs/backup/20261219/` refs and the
[December 6 superseded index](implementation-links-superseded-20261206.md).
