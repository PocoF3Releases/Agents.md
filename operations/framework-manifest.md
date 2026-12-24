# Sync maintained sources and native recovery

Current heads are recorded once in the [source ledger](../state/repositories.yaml).
The [workspace map](source-workspaces.md) explains manually selected checkouts,
component ownership, and stock reference inputs.
The [November 14 verification](../evidence/source-refresh-20261114.md) checks
upstream ancestry, effective routes and exact recovery-tree replay; older runtime
acceptance stays in the [validation register](../state/validation.md).

## Framework selection

Follow the [main organization build guide](https://github.com/PocoF3Releases/.github/blob/main/profile/README.md)
for the manual branch and path selections. The default Alioth build uses the
Evolution X manifest and stock EvoX `bootable/recovery`. Its NXP HAL comes from
LineageOS. Keep release signing keys and the companion GitLab camera source in
their documented paths. After sync, verify the selected Git heads before building.

The [framework override example](manifests/poco-frameworks.xml) selects
PocoF3Releases `aosp-17` for `frameworks/base` and `frameworks/av`. Use it as a
reference when inspecting local manifests. Resolve the effective manifest and
compare the two checked-out HEADs with the ledger before using either fork.

## Recovery overlay

![Recovery source paths](../.github/assets/recovery-paths.svg)

For optional enhanced recovery, use the
[single-repository integration guide](https://github.com/PocoF3Releases/android_bootable_recovery/tree/aosp-17/integration).
Select its `aosp-17` at `bootable/recovery` and use the runner in `integration/`.
The 32 mail patches replay on the main source selection across 31 projects.
A successful final check reports zero pending patches. The standard ROM remains
`lineage_alioth-cp2a-user`. Keep the recovery overlay commits local.

## Known sync maintenance

The November 13 EvoX manifest moved `external/zstd` to its EvoX fork, adding the
framework-services `libzstd` visibility rule. That exact upstream change is in
the checkout. A project-identity transition can require scoped `--force-sync`;
back up its refs/metadata and confirm a clean tree before allowing replacement.

On this host, a pre-existing `git_config.py` edit blocks Repo's self-update.
Preserve it. The supported per-command `REPO_SKIP_SELF_UPDATE=1 repo sync ...`
was used for the scoped dependency sync; it neither disables source verification
nor reconciles the local tool patch. Do not set it globally or use
`--no-repo-verify` to resolve that maintenance conflict.

## Maintained repository ownership

Preserve Evolution-X/LineageOS fork relationships and imported authorship.
The optional recovery integration contains the shared-source compatibility patches. Keep the explicit qcom/sm8250 kernel base from the source ledger; do not
substitute a differently named Xiaomi kernel repository.

Native recovery uses `android_bootable_recovery`. Public tags were removed by the
maintainer; historical branches are retained snapshots, not automatically updated
build inputs. Private signing and camera-development repositories are excluded.
