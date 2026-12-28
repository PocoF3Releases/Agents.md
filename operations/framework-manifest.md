# Sync maintained sources and native recovery

Current heads are recorded once in the [source ledger](../state/repositories.yaml).
The [workspace map](source-workspaces.md) explains manually selected checkouts,
component ownership, and stock reference inputs.
Test results stay in the [validation register](../state/validation.md).

## Framework selection

Follow the [main organization build guide](https://github.com/PocoF3Releases/.github/blob/main/profile/README.md)
for the manual branch and path selections. The default Alioth build uses the
Synkaeon manifest and stock Synkaeon `bootable/recovery`. The NXP HAL is
Synkaeon's too. Keep release signing keys and the companion GitLab camera source in
their documented paths. After sync, verify the selected Git heads before building.

The live checkout uses `.repo/local_manifests/alioth.xml`, which selects all our repositories on `aosp-17`.
The [framework override example](manifests/poco-frameworks.xml) selects
PocoF3Releases `aosp-17` for `frameworks/base` and `frameworks/av`. Use it as a
reference when inspecting local manifests. Resolve the effective manifest and
compare the two checked-out HEADs with the ledger before using either fork.

## Recovery overlay

![Recovery source paths](../.github/assets/recovery-paths.svg)

For optional enhanced recovery, use the
[single-repository integration guide](https://github.com/PocoF3Releases/android_bootable_recovery/tree/aosp-17/integration).
Select its `aosp-17` at `bootable/recovery` and use the runner in `integration/`.
The 29 patches cover 29 projects; the parts for the phone itself are commits in the device trees. A successful final check reports zero pending patches.
A repo sync removes these local commits; run the script again after it. The standard ROM remains
`lineage_alioth-cp4a-user`. Keep the recovery overlay commits local.

## Maintained repository ownership

Preserve Synkaeon/LineageOS fork relationships and imported authorship.
The optional recovery integration contains the shared-source compatibility patches. Keep the explicit qcom/sm8250 kernel base from the source ledger; do not
substitute a differently named Xiaomi kernel repository.

Native recovery uses `android_bootable_recovery`. Public tags were removed by the
maintainer; historical branches are retained snapshots, not automatically updated
build inputs. Private signing and camera-development repositories are excluded.
