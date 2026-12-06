# Alioth workhub

This workhub supports POCO F3 (alioth) development on Evolution X Android 17.
Read [CURRENT_STATE.md](CURRENT_STATE.md), then the topic that owns the task.
Use [INDEX.yaml](INDEX.yaml) for discovery when the route is unclear.

- Work from the user's outcome and completion checks. Verify the checkout, scope,
  and required tools. Keep permission tied to current user scope. Preserve
  unrelated edits and finish authorized steps.
- Build `lineage_alioth-cp2a-user`. Use incremental builds in development and
  `m installclean` for release preparation. Choose build parallelism separately
  from sync. Full ROM builds, flashing, and history rewrites require applicable
  authorization. Native recovery lives in `~/evo`. PBRP has a separate tree.
- Keep `hardware/xiaomi` standalone. Use root for diagnosis and land fixes in
  source. Camera is finalized and reopens only on request.
- Separate source, build, device, and user evidence. Capture and pull a fresh
  uniquely named screenshot before inspecting it. Rerun checks when inputs,
  failures, or uncertainty warrant it.
- Search [prepared reference indexes](operations/repoindex.md) across both trees
  by default. Use scoped live search for current source. Reuse ready caches
  and rebuild indexes only for maintenance.
- Follow [maintenance](operations/maintenance.md) when editing this repo. Run
  `python3 scripts/check.py`. Keep private identifiers and task files out of Git.
- After compaction or handoff, use the [continuity protocol](operations/continuity.md)
  and [resume skill](.agents/skills/alioth-resume/SKILL.md). For tool failures,
  use [bounded recovery](operations/tooling-recovery.md).
