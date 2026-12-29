# kernel.sh [write]: puts /data/local/tmp/Image into the boot image of the running slot and keeps its ramdisk (Magisk).
# Without "write" it only builds and checks the new image. The old image stays in /data/local/tmp/boot-old.img.
S=$(getprop ro.boot.slot_suffix); B=/dev/block/by-name/boot$S; W=/data/local/tmp; M=/data/adb/magisk/magiskboot
[ -s $W/Image ] || { echo "no Image"; exit 1; }
rm -rf $W/kn; mkdir $W/kn; cd $W/kn; cat $B > $W/boot-old.img; $M unpack $W/boot-old.img >/dev/null 2>&1 || exit 1
echo "slot $S old: $(strings kernel | grep -m1 'Linux version 4' | cut -c1-60)"; cp ramdisk.cpio ../rd.old
cp $W/Image kernel; $M repack $W/boot-old.img new.img >/dev/null 2>&1 || exit 1
[ $(stat -c %s new.img) = $(blockdev --getsize64 $B) ] || { echo "size differs"; exit 1; }
mkdir t; cd t; $M unpack ../new.img >/dev/null 2>&1; $M cpio ramdisk.cpio test; r=$?
[ "$(sha256sum < kernel)" = "$(sha256sum < $W/Image)" ] && cmp ramdisk.cpio $W/rd.old && [ $r = 1 ] || { echo "check failed ($r)"; exit 1; }
echo "new: $(strings kernel | grep -m1 'Linux version 4' | cut -c1-60), ramdisk unchanged, Magisk kept"; cd ..
[ "$1" = write ] || exit 0
blockdev --setrw $B; dd if=new.img of=$B bs=4M conv=fsync 2>&1 | tail -1; sync
[ "$(sha256sum < $B)" = "$(sha256sum < new.img)" ] && echo "written and verified" || { dd if=$W/boot-old.img of=$B bs=4M conv=fsync; echo "FAILED, old image restored"; exit 1; }
rm -rf $W/kn $W/rd.old $W/Image
