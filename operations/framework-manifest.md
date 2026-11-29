# Sync Alioth ROM and native recovery

Use [PocoF3Releases/local_manifests](https://github.com/PocoF3Releases/local_manifests/tree/cnb)
for new checkouts. It selects 44 maintained source routes and applies the ROM
and native-recovery changes together. The pinned November 28 source trees were
reproduced with 53 authored patches in isolated checkouts. All 44 final tree IDs
matched the signed build's source trees. The effective Repo manifest retained
all 1,265 project paths, existing component groups and linkfiles.

After installing the manifest as shown in its README:

    repo sync -j50
    python3 .repo/local_manifests/apply-patches.py --check
    python3 .repo/local_manifests/apply-patches.py
    python3 .repo/local_manifests/apply-patches.py --check

The last check should report zero pending patches. The runner preflights checksums,
clean worktrees and full result trees. Update upstream pins and their patches
together. Keep imported authorship and human trailers.

## Recovery overlay

The consolidated patch series includes native recovery, crypto dependencies
and all four original framework and device overlay commits. Shared device trees
remain on their normal ROM branches. Build the ROM with
`lineage_alioth-cp2a-user`; native recovery is built with the ROM. Standalone
PBRP uses its separate checkout.

For existing checkouts, preserve the legacy local manifest files and any local
commits before migrating the project identities. Replace the three Poco XML
overrides together and retain other local inputs, including signing configuration.
The [November 28 source ledger](../state/repositories.yaml) records the original
fork-based checkout and its artifact provenance.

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
