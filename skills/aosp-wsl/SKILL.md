---
name: aosp-wsl
description: Work on AOSP repo checkouts through Windows and WSL, including scoped source searches, kernel/HAL diagnosis, and authorship-preserving backports. Use for Android platform development, not ordinary Android application work.
---

# AOSP through WSL

Keep Git, repo, source indexing and builds inside the Linux filesystem. Resolve the active checkout instead of trusting an old chat path. Read applicable AGENTS.md; load only documentation relevant to the subsystem.

When the agent runs on Windows, call `wsl -d Ubuntu --` with argument arrays, and send complex commands as a Python script over stdin, because nested PowerShell and Bash quoting breaks them.

When the agent runs inside WSL, the phone is on the Windows side: use the Windows `adb.exe` and `fastboot.exe`, give stdin as `</dev/null`, convert paths with `wslpath -w`, and run one ADB command at a time, since parallel ones can hang the server. Stopping such a program from Linux leaves it running on Windows; end it with `taskkill.exe` by process ID and check that it is gone. Decode ADB output as UTF-8 and filter large logs.

Search known repositories with `rg -n` or `git grep`; use `rg --files` for filenames. Exclude out/ and proprietary dump trees unless the task concerns them. Use an existing repoindex only after checking its freshness and CLI help; do not regenerate all indexes for a narrow lookup.

For backports, pin source/base/head, compare final behavior and dependencies, and use patch IDs/range-diff to identify equivalents. Preserve imported authorship and the repository's co-author requirements. Inspect the final cumulative diff, not just commit titles.

Use checkout-provided Clang/LLVM/JDK and build wrappers. Run affected checks or module/kernel targets; a full ROM build needs the user's request. Keep static, compile, and on-device evidence distinct. Root-only diagnostics do not establish production SELinux access. Record the tested revision and restore changed device settings.
