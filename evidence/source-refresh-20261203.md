# December 3 Alioth source refresh

Synced 1258 projects at EvoX manifest `3d7d5f58cc7ed8c38784b71edb7d5b3f156b1d1d`. Four project
identity changes moved to LineageOS sources. Replayed 654 downstream commits
across 17 maintained source branches with December 3 committer dates. Original
authors, author dates and messages were preserved. The remote tips in the
[source ledger](../state/repositories.yaml) were read back after leased updates.

- frameworks/base and frameworks/av advanced upstream. All nine downstream
  patches matched their prior versions in range-diff. The other branch trees
  matched their previous snapshots.
- Redline still uses LineageOS lineage-20 `cc6eef7535ac7d0ffeeb1f6927d7d11bfde3cedc`. Its complete
  tree and Alioth defconfig matched the previous revision.
- Enhanced recovery `c294fa41769256d3c5172f10560094a12c67e13f` was selected in the live
  checkout. Its 31 patches applied across 30 projects and reported zero pending
  on the second check. Both bundled installer checksums passed.
- Verified the Alioth user product, recovery packaging under vendor_boot,
  signing configuration include, and camera LFS files. No build or device test ran.
