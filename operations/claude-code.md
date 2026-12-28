# Claude Code on the Alioth workspace

Claude Code and Codex share the records in this repository. This page covers what is
specific to Claude Code. Checked on December 27, 2026 against the
[best practices](https://claude.dev/blog/rethinking-claude-code-best-practices/), the
[Opus 5.6 guide](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/) and the
[documentation](https://code.claude.com/docs/en/memory).

## Start

Open `~/synkaeon` as the project folder: in Claude Desktop through WSL, or with `claude` if the
CLI is installed in Linux. Opus 5.6 at medium effort is the default and fits most work here.
Raise the effort for hard driver or framework faults instead of writing "think hard" in a prompt.

## How the rules reach a session

Claude Code reads `CLAUDE.md` from the start folder and its parents. A CLAUDE.md in a
subfolder loads only when Claude works on a file there, so starting in `~/synkaeon` does not load
this repository by itself. After a new checkout, install the entry file and the skills:

```bash
cp ~/Agents.md/templates/android-root-CLAUDE.md ~/synkaeon/CLAUDE.md
mkdir -p ~/synkaeon/.claude/skills
for s in ~/Agents.md/.agents/skills/* ~/Agents.md/skills/*; do ln -sfn "$s" ~/synkaeon/.claude/skills/; done
```

The first start asks whether the files from `~/Agents.md` may be imported. `/context` and
`/memory` show what was loaded, and `/skills` lists the skills.

| Kind of information | Place |
| --- | --- |
| Rules for every task, each with its reason | [AGENTS.md](../AGENTS.md), below 200 lines |
| Steps for a kind of work | A skill in `.agents/skills/`, linked from `.claude/skills/` |
| Facts, revisions, tests, releases | The owner listed in [maintenance](maintenance.md#one-owner-per-fact) |
| The maintainer's preferences and open tasks | Claude's memory, `~/.claude/projects/<project>/memory/` |
| Actions that must never happen by accident | Permission rules in the settings; a sentence can be overlooked |

Keep memory short: `MEMORY.md` is an index, and only its first 200 lines or 25 KB load. Each
note holds one fact or preference. Move finished work logs out of the folder.

Memory belongs to the folder path. After moving the checkout, copy `memory/` into the project folder of the
new path, or the next session starts without it. This happened with the move from `~/evo` to `~/synkaeon`.

## Write instructions for current models

- Say what is wanted, why, and how the result is checked. Leave the steps to the model.
- Use normal sentences. Capital letters and "never" lists make the model apply a rule where it does not fit.
- Tie testing to risk. Opus 5.6 tests a lot by default, which helps with drivers and wastes time on texts.
- Remove what the code already shows, and rules for mistakes that current models no longer make.
  `/doctor prompt-audit` looks for these and changes nothing by itself.

## Other pages

Building and testing: [guide](device-testing.md). Active and historical trees: [workspace map](source-workspaces.md).
Finding old code: [indexes](repoindex.md). Commit trailers and publishing: [maintenance](maintenance.md#git-and-privacy).
