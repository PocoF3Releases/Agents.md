# Telegram posts

Two posts belong to a release. **Synkaeon's channel** posts by itself when the pull request in
[Synkaeon/OTA](https://github.com/Synkaeon/OTA) is merged: banner from `images/alioth.webp`, text from
`changelogs/alioth.txt`, download and donation buttons from the JSON files. **Our group**
[PocoF3_Updates](https://t.me/PocoF3_Updates) gets a short post under the banner and a full one after it. The
maintainer posts both; nobody else sends them.

Write `telegram-DATE-short.md` and `telegram-DATE-full.md`, then print them with the length check:

```bash
python3 scripts/telegram.py state/telegram-20261230-short.md
```

- **Limits:** 1024 characters for the short post, because it stands under a picture, and 4096 for the full one.
- **Order:** title in bold, state and date, "Changes since", then Alioth changes before Synkaeon changes, install
  steps if they changed, download, hashtags. Each heading starts with one emoji, each point with `•`.
- **Only what is new** for people on the last published build. Search the previous posts for every point.
- **Only what works on the F3.** A commit in the source is not enough: some fixes need a property or an overlay
  that each device sets. Leave out what could not be confirmed.
- One sentence per point, in the words of a user. No commit IDs, they change with our histories.
- Warnings (clean install, custom kernels, firmware) get a ⚠️ and stay in the short post too.
- End lines with a backslash, so GitHub keeps the line breaks; the script removes them.

Banner highlights come from the same points; see [artwork](release-artwork.md). A draft never
moves the baseline. After publication, update the baseline in the [release ledger](../state/releases.md) and the [current state](../CURRENT_STATE.md).
