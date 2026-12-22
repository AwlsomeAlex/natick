Name:           e2fsprogs
Version:        1.47.4
Release:        1%{?dist}
Summary:        EXT2/3/4 filesystem utilities
License:        GPL-2.0-only
URL:            https://e2fsprogs.sourceforge.net/
Source0:        https://kernel.org/pub/linux/kernel/people/tytso/e2fsprogs/v%{version}/e2fsprogs-%{version}.tar.xz

BuildRequires:  natick-host-make
BuildRequires:  natick-host-ccache
BuildRequires:  natick-host-pkg-config
BuildRequires:  linux-headers
BuildRequires:  libblkid-devel
BuildRequires:  libuuid-devel

%description
Number of utilities for creating, managing, checking, modifying, and correcting the EXT2/3/4 filesystem.

%package libs
Summary:        Shared libraries for e2fsprogs
License:        GPL-2.0-only AND LGPL-2.0-only AND MIT AND BSD-3-Clause AND BSD-3-Clause-UC

%description libs
Shared libraries used by e2fsprogs and other applications.

%package devel
Summary:        Development files for e2fsprogs libraries
License:        GPL-2.0-only AND LGPL-2.0-only AND MIT AND BSD-3-Clause AND BSD-3-Clause-UC
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description devel
Headers, the linker symlink, and pkg-config metadata for e2fsprogs libraries.

%prep
%autosetup

%build
%natick_configure \
    --enable-elf-shlibs \
    --enable-symlink-install \
    --disable-libuuid \
    --disable-libblkid \
    --disable-fsck \
    --disable-nls \
    --disable-fuse2fs

%make_build

%install
# Avoid running build-host ldconfig while installing into cross-buildroot with LDCONFIG=true
%make_install LDCONFIG=true
# TODO: Figure out how e2scrub, service integration and udev integration should be packaged.
#       Once Bash and LVM2 are packaged, we can probably ship this in a e2fsprogs-scrub subpackage
#       Also need a cron daemon to trigger the job
rm -f -- \
    "%{buildroot}%{_sysconfdir}/e2scrub.conf" \
    "%{buildroot}%{_sbindir}/e2scrub" \
    "%{buildroot}%{_sbindir}/e2scrub_all" \
    "%{buildroot}%{_libexecdir}/e2fsprogs/e2scrub_fail" \
    "%{buildroot}%{_prefix}/lib/udev/rules.d/96-e2scrub.rules" \
    "%{buildroot}%{_prefix}/lib/systemd/system/e2scrub@.service" \
    "%{buildroot}%{_prefix}/lib/systemd/system/e2scrub_all.service" \
    "%{buildroot}%{_prefix}/lib/systemd/system/e2scrub_all.timer" \
    "%{buildroot}%{_prefix}/lib/systemd/system/e2scrub_fail@.service" \
    "%{buildroot}%{_prefix}/lib/systemd/system/e2scrub_reap.service" \
    "%{buildroot}%{_mandir}/man8/e2scrub.8"* \
    "%{buildroot}%{_mandir}/man8/e2scrub_all.8"*

# natickOS doesn't provide '-static' and you can't turn it off through e2fsprogs configure.
rm -f -- \
    "%{buildroot}%{_libdir}/libcom_err.a" \
    "%{buildroot}%{_libdir}/libe2p.a" \
    "%{buildroot}%{_libdir}/libext2fs.a" \
    "%{buildroot}%{_libdir}/libss.a"

%files
%license NOTICE
%doc README
%config(noreplace) %{_sysconfdir}/mke2fs.conf
%{_bindir}/chattr
%{_bindir}/lsattr
%{_sbindir}/badblocks
%{_sbindir}/debugfs
%{_sbindir}/dumpe2fs
%{_sbindir}/e2freefrag
%{_sbindir}/e2fsck
%{_sbindir}/e2image
%{_sbindir}/e2label
%{_sbindir}/e2mmpstatus
%{_sbindir}/e2undo
%{_sbindir}/e4crypt
%{_sbindir}/e4defrag
%{_sbindir}/filefrag
%{_sbindir}/logsave
%{_sbindir}/mke2fs
%{_sbindir}/mklost+found
%{_sbindir}/resize2fs
%{_sbindir}/tune2fs
%{_sbindir}/fsck.ext2
%{_sbindir}/fsck.ext3
%{_sbindir}/fsck.ext4
%{_sbindir}/mkfs.ext2
%{_sbindir}/mkfs.ext3
%{_sbindir}/mkfs.ext4
%{_libdir}/e2initrd_helper
%{_mandir}/man1/chattr.1*
%{_mandir}/man1/lsattr.1*
%{_mandir}/man5/e2fsck.conf.5*
%{_mandir}/man5/ext2.5*
%{_mandir}/man5/ext3.5*
%{_mandir}/man5/ext4.5*
%{_mandir}/man5/mke2fs.conf.5*
%{_mandir}/man8/badblocks.8*
%{_mandir}/man8/debugfs.8*
%{_mandir}/man8/dumpe2fs.8*
%{_mandir}/man8/e2freefrag.8*
%{_mandir}/man8/e2fsck.8*
%{_mandir}/man8/e2image.8*
%{_mandir}/man8/e2label.8*
%{_mandir}/man8/e2mmpstatus.8*
%{_mandir}/man8/e2undo.8*
%{_mandir}/man8/e4crypt.8*
%{_mandir}/man8/e4defrag.8*
%{_mandir}/man8/filefrag.8*
%{_mandir}/man8/logsave.8*
%{_mandir}/man8/mke2fs.8*
%{_mandir}/man8/mkfs.ext2.8*
%{_mandir}/man8/mkfs.ext3.8*
%{_mandir}/man8/mkfs.ext4.8*
%{_mandir}/man8/mklost+found.8*
%{_mandir}/man8/resize2fs.8*
%{_mandir}/man8/tune2fs.8*
%{_mandir}/man8/fsck.ext2.8*
%{_mandir}/man8/fsck.ext3.8*
%{_mandir}/man8/fsck.ext4.8*

%files libs
%license NOTICE
%{_libdir}/libcom_err.so.*
%{_libdir}/libe2p.so.*
%{_libdir}/libext2fs.so.*
%{_libdir}/libss.so.*

%files devel
%license NOTICE
%{_includedir}/com_err.h
%{_includedir}/et/
%{_includedir}/e2p/
%{_includedir}/ext2fs/
%{_includedir}/ss/
%{_libdir}/libcom_err.so
%{_libdir}/libe2p.so
%{_libdir}/libext2fs.so
%{_libdir}/libss.so
%{_libdir}/pkgconfig/com_err.pc
%{_libdir}/pkgconfig/e2p.pc
%{_libdir}/pkgconfig/ext2fs.pc
%{_libdir}/pkgconfig/ss.pc
%{_bindir}/compile_et
%{_bindir}/mk_cmds
%{_datadir}/et/
%{_datadir}/ss/
%{_mandir}/man1/compile_et.1*
%{_mandir}/man1/mk_cmds.1*
%{_mandir}/man3/com_err.3*

%changelog
* Mon Dec 21 2026 Alexander Barris <alex@awlsome.com> - 1.47.4-1
- Initial natickOS package of e2fsprogs (e2fsprogs-libs, e2fsprogs-devel)
