---
name: alioth-resume
description: Find out where Alioth work stands when a session has no usable summary, for example after a handoff, a crash or a restart. Not needed when the conversation or its summary already says what comes next.
license: CC0-1.0
---

# Pick up Alioth work

Trust the live state over notes, since notes lag behind:

1. The newest user message decides what to do. An old plan or log is not a request.
2. In each repository the task touches, look at `git status`, the branch and the last commits. Compare with
   `git ls-remote poco aosp-17`. Uncommitted edits belong to someone; keep them.
3. Check whether something is still running or was half finished: a build, an install, a push.
   Look at its real result before you repeat it.
4. `CURRENT_STATE.md` and `state/repositories.yaml` say what is published. Claude's memory index
   lists open points and tools.

Then continue. For work that several sessions share, see `operations/continuity.md`.

Project workflow written for this workhub, CC0-1.0.
