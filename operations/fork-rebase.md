# Rebase a fork onto its upstream base

Every fork has one branch, `aosp-17`. Only the upstreams use other names, such as `cnb`.

## What a history looks like

- One feature or fix per commit, with a message that matches what the commit still does. No mixed topics, no "Combined changes".
- Translations are commits of their own.
- A correction of our own unpublished or recent work goes into the commit that it corrects. What was added and
  removed again does not appear.
- Commits of other authors stay as they wrote them. If their work was replaced, credit them with `Co-authored-by`.
- After any rewrite the files must be byte-identical. Ask the maintainer before a force-push.

On December 24, 2026 all forks were brought to these rules. Commit links in older evidence can point to replaced commits.

[`scripts/rebase_fork.py`](../scripts/rebase_fork.py) moves a linear fork branch
onto the newest upstream commit and proves the result. It works for any fork in the
[source ledger](../state/repositories.yaml) whose history above the upstream base
has no merges (kernel, device and vendor trees).

## Kernel example

The path is that of this repository. Run from `~/evo` so the defconfig check finds the Android Clang prebuilts:

```bash
python3 ~/Agents.md/scripts/rebase_fork.py --repo ~/evo/kernel/xiaomi/sm8250 --upstream https://github.com/LineageOS/android_kernel_qcom_sm8250 --upstream-branch lineage-20 --fork-remote poco-device --fork-branch aosp-17 --check-cmd 'scripts/update_defconfig --check'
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

If upstream rewrote its branch (Evolution X force-pushes `cnb`), the merge-base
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
Android tree, pass `--android-root ~/evo` to the defconfig script.

## 2026-11-22 dry run

`lineage-20` had no commits newer than `abd144b`, so the real fork was already
current. A stale copy of the 350-commit kernel fork, placed four upstream commits
back, rebased in 42 seconds. Its tree was byte-identical to the published tip and
the defconfig check passed. A simulated upstream edit to `kernel/sched/tune.c`
exercised the stop, resolve and `--resume` path. The push path was exercised
against a local test remote only.

## 2026-11-22 kernel rebase

`lineage-20` gained `a5506b1` (fg-gen4 `of_node` leak) and `962c0fd` (ipv6
`fib6_drop_pcpu_from`). All 350 fork commits replayed cleanly in 48 seconds onto
`962c0fd`; verification and the defconfig check passed. Both files are also
changed by us; the hunks do not overlap, and both objects compiled with Clang
r563880c without warnings. Published `aosp-17` `eabea41`; old tip `fe16246` is
`aosp-17-pre-rebase-20261122`. No full kernel build or device boot yet.

## 2026-11-22 device, sepolicy and framework rebases

`scripts/check_fork_bases.py` then found four more forks behind. Each was rebased
with `rebase_fork.py`, verified and pushed with a `<branch>-pre-rebase-20261122`
backup. Local recovery commits were reapplied afterwards with
`apply-recovery-patches.py` (final check: zero pending).

| Fork | Upstream | New tip | Notes |
| --- | --- | --- | --- |
| sm8250-common `aosp-17` | `lineage-24.0` `ae56501` | `fba277b` | GSI AVB keys dropped; erofs revert context adjusted |
| legacy-um `cnb` | `lineage-24.0-legacy-um` `526280b` | `07eb3a0` | LSM wakeup label |
| frameworks/av `cnb` | Evolution X `55743a7` | `d68ec22` | `--old-base afafd74`: drops the HIDL-store commit Evolution X withdrew |
| frameworks/base `cnb` | Evolution X `aeb0a88` | `be4d559` | `--old-base e4f0493`: upstream rewrote `cnb`; 40 new commits by content, none touching our files |

No build or device test of these tips yet.

## 2026-12-19 resync

Eight forks were rebased, every fork-local `Assisted-by` trailer was normalized,
and the recovery series was refreshed. Evolution X rewrote `cnb` again for
frameworks/base and recovery. The remote backup branches were deleted after
verification. [December 19 record](../evidence/source-refresh-20261219.md).

## 2026-12-21 resync

Four forks were behind and replayed without conflicts. Add review fixes as new
commits after `--resume --push`; its verification expects the replayed commit
count. [December 21 record](../evidence/source-refresh-20261221.md).
