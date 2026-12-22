Name:           util-linux
Version:        2.42.4
Release:        3%{?dist}
Summary:        Utilities for probing block devices, checking filesystems, and generating UUIDs
License:        LGPL-2.1-or-later AND BSD-3-Clause
URL:            https://github.com/util-linux/util-linux
Source0:        https://www.kernel.org/pub/linux/utils/util-linux/v2.42/util-linux-%{version}.tar.xz

BuildRequires:  natick-host-make
BuildRequires:  natick-host-ccache
BuildRequires:  natick-host-pkg-config
BuildRequires:  linux-headers

%description
Provides blkid for reporting block-device metadata,
fsck as a front-end to filesystem-specific checkers,
and uuidgen for generating UUIDs.

The libblkid, libuuid, and libmount shared libraries are packaged separately

%package -n libblkid
Summary:        Block device identification library
License:        LGPL-2.1-or-later

%description -n libblkid
Probes block devices for filesystems and other on-disk formats and reads metadata such as filesystem labels and UUIDs.

%package -n libblkid-devel
Summary:        Development files for libblkid
License:        LGPL-2.1-or-later
Requires:       libblkid%{?_isa} = %{version}-%{release}

%description -n libblkid-devel
Headers, the linker symlink, and pkg-config metadata for libblkid.

%package -n libuuid
Summary:        UUID generation and manipulation library
License:        BSD-3-Clause

%description -n libuuid
Provides functions for generating, parsing, formatting, and comparing universally unique identifiers (UUIDs).

%package -n libuuid-devel
Summary:        Development files for libuuid
License:        BSD-3-Clause
Requires:       libuuid%{?_isa} = %{version}-%{release}

%description -n libuuid-devel
Headers, the linker symlink, and pkg-config metadata for libuuid.

%package -n libmount
Summary:        (un)mount operations, filesystem table parsing, locking, and option management library
License:        LGPL-2.1-or-later

%description -n libmount
Used to parse /etc/fstab, /etc/mtab and /proc/self/mountinfo files, manage mtab file, evaluate mount options, etc.

%package -n libmount-devel
Summary:        Development files for libmount
License:        LGPL-2.1-or-later
Requires:       libmount%{?_isa} = %{version}-%{release}

%description -n libmount-devel
Headers, the linker symlink, and pkg-config metadata for libmount.

%prep
%autosetup -n util-linux-%{version}

%build
%natick_configure \
    --enable-shared \
    --disable-static \
    --disable-all-programs \
    --enable-libblkid \
    --enable-libuuid \
    --enable-libmount \
    --enable-blkid \
    --enable-uuidgen \
    --enable-fsck \
    --disable-asciidoc \
    --disable-gtk-doc \
    --disable-nls \
    --disable-bash-completion \
    --without-python \
    --without-systemd \
    --without-udev \
    --without-econf

%make_build

%install
%make_install
rm -f -- "%{buildroot}%{_libdir}/libblkid.la"
rm -f -- "%{buildroot}%{_libdir}/libuuid.la"
rm -f -- "%{buildroot}%{_libdir}/libmount.la"
rm -f -- "%{buildroot}%{_mandir}/man5/terminal-colors.d.5"*

%files
%license COPYING
%{_sbindir}/blkid
%{_sbindir}/fsck
%{_bindir}/uuidgen
%{_mandir}/man8/blkid.8*
%{_mandir}/man8/fsck.8*
%{_mandir}/man1/uuidgen.1*

%files -n libblkid
%license libblkid/COPYING
%license Documentation/licenses/COPYING.LGPL-2.1-or-later
%{_libdir}/libblkid.so.*

%files -n libblkid-devel
%{_includedir}/blkid/
%{_libdir}/libblkid.so
%{_libdir}/pkgconfig/blkid.pc
%{_mandir}/man3/libblkid.3*

%files -n libuuid
%license libuuid/COPYING
%license Documentation/licenses/COPYING.BSD-3-Clause
%{_libdir}/libuuid.so.*

%files -n libuuid-devel
%{_includedir}/uuid/
%{_libdir}/libuuid.so
%{_libdir}/pkgconfig/uuid.pc
%{_mandir}/man3/uuid*.3*

%files -n libmount
%license libmount/COPYING
%license Documentation/licenses/COPYING.LGPL-2.1-or-later
%{_libdir}/libmount.so.*

%files -n libmount-devel
%{_includedir}/libmount/
%{_libdir}/libmount.so
%{_libdir}/pkgconfig/mount.pc

%changelog
* Mon Dec 21 2026 Alexander Barris <alex@awlsome.com> - 2.42.4-3
- Repackage libblkid under util-linux
- Additionally build libuuid library (and development headers)
- Additionally build libmount library (and development headers)
- Additionally build blkid, uuidgen, fsck binaries (util-linux base package)

* Wed Dec 16 2026 Alexander Barris <alex@awlsome.com> - 2.42.4-2
- Include Linux kernel headers as build time dependency

* Thu Nov 19 2026 Alexander Barris <alex@awlsome.com> - 2.42.4-1
- Initial port of libblkid from BTR to spec file
