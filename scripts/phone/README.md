# Phone tools

For work on the F3 from WSL. They need root on the phone and an authorized ADB connection.

```bash
P=~/Agents.md/scripts/phone/f3.py
$P health            # build, services, crashes, denials, GPU faults, battery
$P save before       # settings, volumes and ringer mode
$P mute              # fails if a stream is still audible
$P run test.sh       # a local script, as root
$P shot page.png https://example.org
$P restore before    # puts every difference back and says what is left
```

Saved states contain private data, so they stay in `~/.cache/alioth-phone`. Calls to ADB wait for each
other, because parallel ones can hang the Windows server.

## Install a ROM

`install/install.sh ROM.zip` writes the ROM into the slot that is not running and keeps the data. The file
`ROM.zip.sha256sum` must lie beside it. `--print` shows the phone's part without doing anything. To keep
Magisk, run `f3.py run install/root.sh` before the restart. It checks the image before and after writing.

The small helper `ue.jar` is built once from the ROM tree:

```bash
E=~/synkaeon; W=$(mktemp -d); cd ~/Agents.md/scripts/phone/install
$E/prebuilts/jdk/jdk25/linux-x86/bin/javac -cp $E/prebuilts/sdk/current/system/android.jar -d $W Ue.java
$E/out/host/linux-x86/bin/d8 --min-api 34 --lib $E/prebuilts/sdk/current/system/android.jar --output ue.jar $W/*.class
```

Checked on December 27, 2026: every `f3.py` command on the phone; `install.sh` only with `--print`, where
it gave the same script that installed the December 26 release. A full install with this version is still open.

`kernel.sh [write]` puts a kernel `Image` from `/data/local/tmp` into the running slot and keeps Magisk. Without `write` it only checks the new image.
