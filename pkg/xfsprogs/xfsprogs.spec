Name:           xfsprogs
Version:        7.3.0
Release:        1%{?dist}
Summary:        XFS filesystem utilities
License:        GPL-2.0-only AND LGPL-2.1-only
URL:            https://xfs.wiki.kernel.org
Source0:        https://www.kernel.org/pub/linux/utils/fs/xfs/xfsprogs/xfsprogs-%{version}.tar.xz

BuildRequires:  natick-host-make
BuildRequires:  natick-host-pkg-config
BuildRequires:  natick-host-ccache
BuildRequires:  linux-headers
BuildRequires:  libblkid-devel
BuildRequires:  libuuid-devel
BuildRequires:  liburcu-devel
BuildRequires:  libinih-devel

%description
Number of utilities for creating, managing, checking, modifying, and correcting the XFS filesystem.

%package devel
Summary:        Development files for xfsprogs
License:        GPL-2.0-only AND LGPL-2.1-only

%description devel
Headers for xfsprogs.

%prep
%autosetup

%build
BUILD_CC="${HOSTCC:-cc}" %natick_configure \
    --disable-gettext \
    --disable-scrub \
    --disable-healer \
    --with-systemd-unit-dir=no \
    --with-crond-dir=no \
    --with-udev-rule-dir=no

%make_build

%install
%natick_make_destdir install
%natick_make_destdir install-dev

# Remove libhandle library, as its statically compiled into XFS utilities
rm -f -- \
    "%{buildroot}%{_libdir}/libhandle."* \
    "%{buildroot}%{_mandir}/man3/"*handle*.3 \
    "%{buildroot}%{_includedir}/xfs/handle.h" \
    "%{buildroot}%{_includedir}/xfs/jdm.h"

# FIXME: Re-add xfs_property when Bash is packaged.
# xfs_property is a Bash wrapper around xfs_io/xfs_db
rm -f -- \
    "%{buildroot}%{_sbindir}/xfs_property" \
    "%{buildroot}%{_mandir}/man8/xfs_property.8"*

# FIXME: Re-add xfs_protofile when Python 3 is packaged.
# xfs_protofile generates a protofile for mkfs.xfs
rm -f -- \
    "%{buildroot}%{_sbindir}/xfs_protofile" \
    "%{buildroot}%{_mandir}/man8/xfs_protofile.8"*

%files
%license LICENSES/GPL-2.0 LICENSES/LGPL-2.1
%{_sbindir}/fsck.xfs
%{_sbindir}/mkfs.xfs
%{_sbindir}/xfs_*
%{_datadir}/xfsprogs/mkfs/*.conf
%{_datadir}/doc/xfsprogs/README
%{_datadir}/doc/xfsprogs/CHANGES.gz
%{_datadir}/doc/xfsprogs/CREDITS
%{_mandir}/man5/
%{_mandir}/man8/

%files devel
%license LICENSES/GPL-2.0 LICENSES/LGPL-2.1
%{_includedir}/xfs/*.h
%{_mandir}/man2/
%{_mandir}/man3/xfsctl.3*

%changelog
* Mon Dec 21 2026 Alexander Barris <alex@awlsome.com> - 7.3.0-1
- Initial natickOS package of xfsprogs (xfsprogs-devel)
