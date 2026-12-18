# Booting natickOS

At the moment, natickOS can only be booted from a generated disk image (`natick.img`) from the image script (`image.sh`). I plan on making an ISO for it soon...

Since the image uses the system's GRUB modules for its respective target architecture, it only supports UEFI booting.

## x86_64 on Rocky Linux (OVMF/QEMU/KVM)

Create a writable firmware variable file

```bash
images=out/x86_64-linux-musl/disk/images
cp -n /usr/share/edk2/ovmf/OVMF_VARS.fd "$images/OVMF_VARS.fd"
```

```bash
/usr/libexec/qemu-kvm \
    -machine q35 -accel kvm -cpu host -m 1G -smp 2 \
    -drive if=pflash,format=raw,readonly=on,file=/usr/share/edk2/ovmf/OVMF_CODE.fd \
    -drive "if=pflash,format=raw,file=$images/OVMF_VARS.fd" \
    -drive "file=$images/natick.img,format=raw,if=none,id=rootdisk" \
    -device virtio-blk-pci,drive=rootdisk \
    -nographic -no-reboot
```

## aarch64 on Apple Silicon (UEFI/QEMU/HVF)

```bash
image=out/aarch64-linux-musl/disk/images/natick.img
qemu-system-aarch64 \
    -machine virt -accel hvf -cpu host -m 1G -smp 2 \
    -bios "$(brew --prefix qemu)/share/qemu/edk2-aarch64-code.fd" \
    -drive "file=$image,format=raw,if=none,id=rootdisk" \
    -device virtio-blk-device,drive=rootdisk \
    -nographic -no-reboot
```