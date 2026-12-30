# Rebase a fork onto its upstream base

Every fork has one branch, `aosp-17`. The official copies in Synkaeon-Devices use `cnb`, as the upstreams do.

## What a history looks like

- One feature or fix per commit, with a message that matches what the commit still does. No mixed topics, no "Combined changes".
- Translations are commits of their own.
- README lines go into the commit of the change they describe, never into a commit of their own. They name other commits by title.
- A correction of our own unpublished or recent work goes into the commit that it corrects. What was added and
  removed again does not appear.
- Commits of other authors stay as they wrote them. If their work was replaced, credit them with `Co-authored-by`.
- After any rewrite the files must be byte-identical. Force-push with a lease and keep the old head in a local ref.

On December 24, 2026 all forks were brought to these rules. Commit links in older evidence can point to replaced commits.

[`scripts/rebase_fork.py`](../scripts/rebase_fork.py) moves a linear fork branch
onto the newest upstream commit and proves the result. It works for any fork in the
[source ledger](../state/repositories.yaml) whose history above the upstream base
has no merges (kernel, device and vendor trees).

## Kernel example

The path is that of this repository. Run from `~/synkaeon` so the defconfig check finds the Android Clang prebuilts:

```bash
python3 ~/Agents.md/scripts/rebase_fork.py --repo ~/synkaeon/kernel/xiaomi/sm8250 --upstream https://github.com/LineageOS/android_kernel_qcom_sm8250 --upstream-branch lineage-20 --fork-remote poco --fork-branch aosp-17 --check-cmd 'scripts/update_defconfig --check'
```

- No new upstream commits: it prints `nothing to rebase` and changes nothing.
- Otherwise it rebases onto a local `rebase/aosp-17` branch and verifies the result.
  Nothing is pushed until you add `--push`.
- On a conflict it stops (exit 2). Resolve the files, keeping both the upstream
  change and our intent, then `git add` them. Run `git rebase --continue` until it
  finishes, then rerun the same command with `--resume`.
- Review the "changed by both sides" files and any "patch adjusted" commits.
  Then rerun with `--resume --push`. The old tip is pushed to
  `aosp-17-pre-rebase-YYYYMMDD` before a leased force-push.
- After the published tip is verified, keep the old tip as a local
  `refs/backup/YYYYMMDD/<branch>` ref and delete the remote backup branch.

If upstream rewrote its branch (Evolution X did this with `cnb-q2`), the merge-base
is too old and would replay rewritten upstream commits. Pass `--old-base` with
the last upstream commit directly under our commits.
`scripts/check_fork_bases.py` shows this as large `behind` and `ours` counts.
`git cherry <upstream> <fork>` then marks only our commits with `+`.

The fork checker compares the published revisions recorded in the ledger with
the current primary upstream heads. Its exit status is `0` for a complete,
current check, `1` when a verified fork is behind, or `2` when a primary check
is incomplete. The summary also reports standalone sources. Older compatibility
branches are informational. Compare the ledger's fork heads with the remote
before acting on its results.

## What the verification guarantees

Replay project commits with the current Kyiv committer date. Preserve the author
identity, author date, message and exact upstream commit objects.

- Every kept commit keeps its author, author date and message.
- Patches git found already upstream are dropped and counted.
- Files changed only by us equal our old tip.
- Files changed only upstream equal the new base.
- Files changed by both sides are listed for review.

`--check-cmd` adds a repository check. For the kernel, `scripts/update_defconfig
--check` regenerates the tracked `alioth_defconfig` and must match it. If upstream
changes a Kconfig fragment, run `scripts/update_defconfig` without `--check` and
add the regenerated defconfig before pushing. When the kernel is not under an
Android tree, pass `--android-root ~/synkaeon` to the defconfig script.

## After the push

Add review fixes as new commits only after `--resume --push`: the check expects the number of replayed commits.
Then [apply the recovery patches again](framework-manifest.md#recovery-overlay) in the local checkout.
