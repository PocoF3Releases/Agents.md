#!/bin/bash
# install.sh ROM.zip: installs a ROM into the slot that is not running and keeps all data.
# ROM.zip.sha256sum must lie beside it. With --print it only shows the script for the phone.
# --erase (after --print, if both) makes the next restart erase all data. Use it when the signing keys change:
# a factory reset started by hand before the first start can cancel a Virtual A/B update.
# Afterwards run root.sh with f3.py to keep Magisk, then restart.
set -e
[ "$1" = --print ] && { PRINT=1; shift; }
[ "$1" = --erase ] && { ERASE="POWERWASH=1"; shift; }
Z=$(realpath "$1"); D=$(dirname "$(realpath "$0")"); A=${ADB:-/mnt/d/platform-tools/adb.exe}; W=$(mktemp -d); trap 'rm -rf "$W"' EXIT
OFF=$(unzip -p "$Z" META-INF/com/android/metadata | grep -a '^ota-property-files' | grep -oE 'payload\.bin:[0-9]+' | cut -d: -f2)
H=$(unzip -p "$Z" payload_properties.txt | tr '\n' ' ')$ERASE; SZ=$(echo "$H" | grep -oE 'FILE_SIZE=[0-9]+' | cut -d= -f2); SUM=$(cut -c1-64 "$Z.sha256sum")
[ -n "$OFF" ] && [ -n "$SZ" ] && [ ${#SUM} = 64 ] || { echo "this file is not a complete ROM package"; exit 1; }
cat > "$W/ota.sh" <<X
[ "\$(sha256sum < /data/local/tmp/ota.zip | cut -c1-64)" = "$SUM" ] || { echo "zip damaged"; exit 1; }
mv /data/local/tmp/ota.zip /data/ota_package/ota.zip
chown system:cache /data/ota_package/ota.zip; chmod 660 /data/ota_package/ota.zip; restorecon /data/ota_package/ota.zip; ls -Z /data/ota_package/ota.zip
CLASSPATH=/data/local/tmp/ue.jar nohup app_process /data/local/tmp Ue file:///data/ota_package/ota.zip $OFF $SZ $H > /data/local/tmp/ue.log 2>&1 < /dev/null &
sleep 12; cat /data/local/tmp/ue.log
X
[ -n "$PRINT" ] && { cat "$W/ota.sh"; exit; }
[ -f "$D/ue.jar" ] || { echo "build ue.jar first, see README.md"; exit 1; }
cp "$D/ue.jar" "$W/"; for f in ue.jar ota.sh; do "$A" push "$(wslpath -w "$W/$f")" /data/local/tmp/$f </dev/null >/dev/null; done
"$A" push "$(wslpath -w "$Z")" /data/local/tmp/ota.zip </dev/null | tail -1
timeout 90 "$A" shell 'su -c "rm -f /data/local/tmp/ue.log; sh /data/local/tmp/ota.sh"' </dev/null | tr -d '\r' | tail -2
until L=$(timeout 9 "$A" shell 'su -c "tail -1 /data/local/tmp/ue.log"' </dev/null | tr -d '\r'); echo "$L" | grep -qE 'complete|rror|xception|damaged'; do sleep 8; done; echo "$L"
