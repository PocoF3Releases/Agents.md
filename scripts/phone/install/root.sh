# patches the freshly installed boot image of the inactive slot with Magisk and writes it back
case "$(getprop ro.boot.slot_suffix)" in _a) T=b; N=1; C=a;; _b) T=a; N=0; C=b;; *) exit 1;; esac
B=/dev/block/by-name/boot_$T; W=/data/local/tmp; echo "running $C, target $T"
grep -q 'complete error=0' $W/ue.log || { echo "update not complete"; exit 1; }
rm -rf $W/mg; cp -r /data/adb/magisk $W/mg; cd $W/mg; mkdir cur; cd cur
cat /dev/block/by-name/boot_$C > cur.img; ../magiskboot unpack cur.img >/dev/null 2>&1; ../magiskboot cpio ramdisk.cpio "extract .backup/.magisk m" 2>/dev/null; echo "current:"; cat m; P=$(grep PREINITDEVICE m | cut -d= -f2); cd ..; rm -rf cur
[ -n "$P" ] || exit 1
cat $B > $W/boot-new.img
KEEPVERITY=false KEEPFORCEENCRYPT=true RECOVERYMODE=false PREINITDEVICE=$P sh ./boot_patch.sh $W/boot-new.img || exit 1
mkdir t; cd t; ../magiskboot unpack ../new-boot.img >/dev/null 2>&1; ../magiskboot cpio ramdisk.cpio test; r=$?; echo "ramdisk test $r (1 = Magisk)"; [ $r = 1 ] || exit 1; strings kernel | grep -m1 'Linux version 4' | cut -c1-60; cd ..; rm -rf t
[ $(stat -c %s new-boot.img) = $(blockdev --getsize64 $B) ] || { echo "size differs"; exit 1; }
[ "$(sha256sum < $B)" = "$(sha256sum < $W/boot-new.img)" ] || exit 1
blockdev --setrw $B; dd if=new-boot.img of=$B bs=4M conv=fsync 2>&1 | tail -1; sync
[ "$(sha256sum < $B)" = "$(sha256sum < new-boot.img)" ] && echo "root image verified"
/data/adb/magisk/bootctl get-active-boot-slot; /data/adb/magisk/bootctl is-slot-bootable $N; echo "bootable rc $?"
