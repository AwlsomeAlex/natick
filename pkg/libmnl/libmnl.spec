Name:           libmnl
Version:        1.0.5
Release:        1%{?dist}
Summary:        Minimal userspace library for Netlink
License:        LGPL-2.1-or-later
URL:            https://netfilter.org/projects/libmnl/
Source0:        https://www.netfilter.org/pub/libmnl/libmnl-%{version}.tar.bz2

BuildRequires:  natick-host-make
BuildRequires:  natick-host-ccache
BuildRequires:  linux-headers

%description
Provides helpers for building, parsing, and exchanging Netlink messages with the Linux kernel.

%package devel
Summary:        Development files for libmnl
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       linux-headers

%description devel
Headers, the linker symlink, and pkg-config metadata for libmnl.

%prep
%autosetup -p1

%build
%natick_configure \
    --enable-shared \
    --disable-static \
    --without-doxygen

%make_build

%install
%make_install
rm -f -- "%{buildroot}%{_libdir}/libmnl.la"

%files
%license COPYING
%{_libdir}/libmnl.so.0*

%files devel
%{_includedir}/libmnl/
%{_libdir}/libmnl.so
%{_libdir}/pkgconfig/libmnl.pc

%changelog
* Sun Nov 29 2026 Alexander Barris <alex@awlsome.com> - 1.0.5-1
- Initial natickOS package of libmnl (-devel)
