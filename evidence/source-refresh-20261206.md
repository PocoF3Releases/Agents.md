# December 6 Alioth source refresh and publication

Synced 1,258 Evolution X Repo projects at manifest `3d7d5f58cc7e` and checked
eight separately selected checkouts. The new upstream project contents cover
OTA, LMOFreeform, Settings, app resources and extract-utils. The retained kernel
tip is `1a1114a`.

## Published framework

Published [frameworks/base cnb at d3f09a6](https://github.com/PocoF3Releases/frameworks_base/commit/d3f09a69b49f9f5c281b83078c832c3d2c6b219a)
after replaying six fork-side commits on [Evolution X ae3e2da](https://github.com/Evolution-X/frameworks_base/commit/ae3e2da0cbce1c12b9fc61a87eb52c2d1b661900).
Patch IDs, author identities, author dates and messages matched, and the
resulting tree matched the trial merge. Read back the branch after the
expected-head leased update. All other selected ROM branch tips matched
their prepared revisions.

The live `frameworks/base` checkout is `42e4bb36ea9e`, which adds the local
Keystore2 recovery overlay to the published tip. The
[source ledger](../state/repositories.yaml) separates the overlay HEADs from
the published fork refs. The [USB proxy anchor](../state/implementation-commits.md)
now points to the rebased implementation.

## Rebuild preparation

- Reapplied all 31 authored recovery patches across 30 projects. The final
  recovery preflight reported zero pending and the source worktrees were clean.
- Regenerated the Alioth defconfig with Android Clang `r563880c` and verified a
  byte match. Verified both camera LFS objects and both recovery installer hashes.
- Selected `lineage_alioth-cp2a-user`, checked the signing inputs, and ran
  `m -j8 nothing`. The complete build graph passed in 13:58.

The graph check establishes build configuration readiness.
[Build and device acceptance](../state/validation.md) identifies the actual
artifacts used for prior checks.
