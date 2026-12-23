# Building natickOS

This repository contains a Dev Container that acts as a good base for building natickOS. Including a mechanism to install all host dependencies is on the backlog, so follow below for now.

## Host Dependencies
Install the following packages on the host operating system (so far have only tested building on Rocky Linux 10).

### Rocky Linux 10

These commands should be similar and work on other Enterprise Linuxes.

```bash
sudo dnf install epel-release
sudo dnf config-manager --set-enabled crb
sudo dnf groupinstall "Development Tools"
sudo dnf install llvm-toolset llvm-devel bc bison flex cmake ninja-build ccache \
    git curl xz bzip2 gzip zstd patch python3 pkgconf-pkg-config cpio jq \
    openssl-devel elfutils-libelf-devel kmod rpm rpm-build perl-core meson createrepo_c
```

To build a natickOS disk, also install

```bash
sudo dnf install gperf grub2-tools-extra dosfstools mtools e2fsprogs util-linux grub2-efi-x64-modules grub2-efi-aa64-modules
```

You only need the GRUB module for the target you intend to build, so `grub2-efi-x64-modules` for `x86_64` and `grub2-efi-aa64-modules` for `aarch64`.

## Build the toolchain

Supported architectures:
- `x86_64`
- `aarch64`

You're gonna need a hard sell for me to support anything else. There's plenty of other distros out there, and if it doesn't support that architecture, try NetBSD!

```bash
arch=<ARCH>
./toolchain.sh build --target "$arch"
```

To override an existing toolchain, add `--overwrite`. Sources are cached per version under `build/src/` and are shared by all targets.

## Build natickOS packages

`build.sh` is natickOS's build system. Available packages ported to natickOS are underneath `pkg/` and can be built by running

```bash
arch=<ARCH>
package=<PKG>
./build.sh build --target "$arch" --package "$package"
```

Like the toolchain script, a package build can be overwritten with `--overwrite`. This will also rebuild all sub-RPMs.

### Dependency Resolution

`build.sh` uses the host's `dnf` package manager to resolve the target spec's `BuildRequires` from locally already-built RPMs.

It works by maintaining repository metadata (built by `createrepo_c`) under `build/rpm/$arch-linux-musl/repo/` of all locally built RPMs. It doesnt' host the RPMs themselves, it merely uses the metadata to aide the build script. with buildtime dependency resolution.

### Quirks to note
* `build.sh` will call `sudo` for DNF's download-only step. It then extracts the RPMs into a temporary RPM-only sysroot w/o running scriplets.
* Build `musl` first, as DNF will resolve `musl-devel` (and `musl`, naturally) for literally every other package so that they utilize the system-packaged C library.
* You can use a pre-indexed local YUM repository by setting `NATICK_BUILD_REPO` to its path. `build.sh` won't assume control of this path, so its on you to move built-RPMs into it and re-run `createrepo_c`.
* Supplying `NATICK_SYSROOT` means you did the work to resolve a package's dependencies, and the dependency extraction code is skipped. Here be dragons.

## Build a natickOS disk image

The current packages required to build a runnable disk image are the following:

```bash
arch=<ARCH>
for pkg in natick-filesystem natick-base \
        musl linux busybox llvm-runtimes \
        pkgconf libite libuev finit \
        zstd xz zlib openssl ncurses \
        ca-certificates kmod util-linux eudev \
        libcap libmnl iproute2 dhcpcd \
        libinih liburcu e2fsprogs xfsprogs \
        mandoc vim \
        natick-disk; do
    ./build.sh build --target "$arch" --package "$pkg"
done
```

Use the `image.sh` to build a natickOS disk image

```bash
arch=<ARCH>
./image.sh build --target "$arch" --profile disk
```

The bootable disk will be placed in `out/$arch-linux-musl/disk/images/natick.img`

### Quirks to note
* `image.sh` installs the disk's exact RPM set in a transaction that leaves an RPM database on the disk.