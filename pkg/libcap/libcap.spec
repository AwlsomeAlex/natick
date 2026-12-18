Name:           libcap
Version:        2.78
Release:        1%{?dist}
Summary:        Linux capabilities library
License:        BSD-3-Clause OR GPL-2.0-only
URL:            https://sites.google.com/site/fullycapable/Home
Source0:        https://www.kernel.org/pub/linux/libs/security/linux-privs/libcap2/libcap-%{version}.tar.xz

BuildRequires:  natick-host-make
BuildRequires:  natick-host-ccache

%description
Provides a userspace API for inspecting and manipulating Linux process and file capabilities (POSIX.1e draft)

%package devel
Summary:        Development files for libcap
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       linux-headers

%description devel
Headers, the linker symlink, and pkg-config metadata for libcap.

%prep
%autosetup -p1

%build
%natick_make_build -C libcap libcap.so libcap.pc \
    prefix=%{_prefix} lib=lib SHARED=yes USE_GPERF=no \
    BUILD_CC="${HOSTCC:-cc}" OBJCOPY="${OBJCOPY:-objcopy}"

%install
%natick_make_destdir -C libcap install-shared-cap \
    prefix=%{_prefix} lib=lib SHARED=yes USE_GPERF=no \
    BUILD_CC="${HOSTCC:-cc}" OBJCOPY="${OBJCOPY:-objcopy}"

%files
%license License
%{_libdir}/libcap.so.2*

%files devel
%{_includedir}/sys/capability.h
%{_libdir}/libcap.so
%{_libdir}/pkgconfig/libcap.pc

%changelog
* Sun Nov 29 2026 Alexander Barris <alex@awlsome.com> - 2.78-1
- Initial natickOS package of libcap (-devel)
