Build qemu
1. `git clone git://git.qemu.org/qemu.git`
2. `sudo yum install glib2-devel pixman-devel`
3. `cd qemu`
4. `git submodule update --init dtc`
5. `./configure --target-list=aarch64-softmmu --enable-curses --enable-tools --enable-modules --enable-guest-agent`
6. `make`

Build rootfs image (default root pw is centos)
1. `mkdir root`
2. `dd if=/dev/zero of=./arch_rootfs.ext4 bs=1M count=$((4 * 1024))`
3. `mkfs.ext4 ./arch_rootfs.ext4`
4. `sudo mount ./arch_rootfs.ext4 ./root`
5. `wget http://mirror.centos.org/altarch/7/isos/aarch64/CentOS-7-aarch64-rootfs-7.4.1708.tar.xz`
6. `sudo bsdtar -xpf CentOS-7-aarch64-rootfs-7.4.1708.tar.xz -C ./root`
7. `sync`
8. `cp ./root/boot/vmlinuz-4.11.0-22.el7a.aarch64 .`
9. `cp ./root/boot/initramfs-4.11.0-22.el7a.aarch64.img .`
10. `~/$ sudo umount ./root`

Launch qemu

```bash
./aarch64-softmmu/qemu-system-aarch64 -M virt -m 2048 -cpu cortex-a53 /
    -kernel vmlinuz-4.11.0-22.el7a.aarch64 /
    -initrd initramfs-4.11.0-22.el7a.aarch64.img /
    -drive if=none,file=centos_rootfs.ext4,format=raw,id=vda /
    -device virtio-blk-pci,drive=vda /
    -append "root=/dev/vda rw roottype=ext4" / 
    -nographical
```
