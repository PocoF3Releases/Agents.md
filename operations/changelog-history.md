# Collect next-release history

Use `scripts/release_history.py` inside the existing Linux checkout. This tool
runs Git reads and optionally creates local retention refs under refs/changelog;
it never syncs, checks out code, builds, flashes or generates release prose.
Private working files belong below `~/synkaeon/.repo/`, not in this repository. Output files and retention refs are
never replaced silently: use a new name for a new checkpoint.

## Comparison and eligibility

Equal commit/tree projects are suppressed. Symmetric stable-patch comparison
removes equivalent cherry-picks and rebases; empty metadata commits are skipped.
A disposable isolated Git index also checks whether candidate patches already
exist in the baseline, without touching the checkout/index. Changes to files
with no remaining net delta and LFS storage-only configuration are excluded.
Candidate records include the final net diff summary. This is evidence collection,
not automatic semantic classification: adapted patches, partial squashes, merges,
reversions and previously announced behavior require final-diff review. A
candidate subject alone never establishes a new feature or runtime acceptance.

Before writing copy, review every candidate against the net diff, the latest
confirmed published posts and the [announced topics](../state/releases.md#already-announced--cumulative-ledger).
The cutoff is always the last published build. Omit docs/tests/tooling, dropped
experiments, repeated recovery/Parts/Dolby features and message-only rewrites.
Group shared main/recovery copies once. Move only genuine, still-present
user-visible changes into the reviewed list; preserve per-feature test limits.

After the rebuild, retain its exact source manifest and ZIP hash, confirm input
heads did not move during compilation and reconcile the completed artifact with
the checkpoint. Do not call a current checkout snapshot the build's manifest.
Publication and device acceptance remain separate from successful collection.
