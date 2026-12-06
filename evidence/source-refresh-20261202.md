# December 2 Alioth source refresh

Repo synchronized 1258 projects using EvoX manifest `fd007be3ddb59f643f975c58ae57a3ec3d5f47f6`.
Replayed 653 downstream commits at December 2 committer dates and preserved their
original authors, author dates and commit messages. All 17 published source branch
tips were verified after leased force-pushes. The public heads are in the
[source ledger](../state/repositories.yaml).

- Current EvoX framework and LineageOS Xiaomi hardware changes are included.
  Range-diffs match every retained downstream patch in the three changed trees.
- EvoX removed its temporary Codec2 HIDL bufferpool helper from `frameworks/av`.
  The selected Alioth media and module sources contain no callers.
- Redline uses LineageOS qcom/sm8250 lineage-20 `cc6eef7535ac7d0ffeeb1f6927d7d11bfde3cedc`.
  The complete kernel tree and Alioth defconfig are identical to the previous tip.
- The stock build selects EvoX recovery `7b91de6e4ca09f1be596a69f45a51764b0a56e45`.
  The optional recovery branch retains Magisk and APatch with identical installer
  trees. All 31 overlay patches applied on 30 refreshed source trees, and the
  second preflight found zero pending.
- Verified the companion camera vendor checkout and LFS objects, the signed-build
  configuration include, and the main default sources. No build or phone test ran.
