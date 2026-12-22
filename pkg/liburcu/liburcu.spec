# Package maintainers/distros typically refer to 'liburcu' as 'userspace-rcu'
%global natick_update_upstream_name userspace-rcu

Name:           liburcu
Version:        0.15.7
Release:        1%{?dist}
Summary:        liburcu is a userspace RCU (read-copy-update) library
License:        LGPL-2.1-or-later
URL:            https://liburcu.org/
Source0:        https://lttng.org/files/urcu/userspace-rcu-%{version}.tar.bz2

BuildRequires:  natick-host-make
BuildRequires:  natick-host-ccache
BuildRequires:  libcxx-devel

%description
liburcu is a LGPLv2.1 userspace RCU (read-copy-update) library. This data synchronization library provides read-side access which scales linearly with the number of cores.

%package devel
Summary:        Development files for liburcu
License:        LGPL-2.1-only AND LGPL-2.1-or-later AND MIT AND LicenseRef-Boehm-GC
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
Headers, the linker symlink, and pkg-config metadata for liburcu.

%prep
%autosetup -n userspace-rcu-%{version}

%build
%natick_configure \
    --disable-static

%make_build

%install
%make_install
rm -f -- "%{buildroot}%{_libdir}/"liburcu*.la

%files
%license %{_docdir}/userspace-rcu/LICENSE.md
%{_libdir}/liburcu-bp.so.8*
%{_libdir}/liburcu-cds.so.8*
%{_libdir}/liburcu-common.so.8*
%{_libdir}/liburcu-mb.so.8*
%{_libdir}/liburcu-memb.so.8*
%{_libdir}/liburcu-qsbr.so.8*
%{_libdir}/liburcu.so.8*

%files devel
%{_includedir}/urcu
%{_includedir}/urcu*.h
%{_libdir}/liburcu-bp.so
%{_libdir}/liburcu-cds.so
%{_libdir}/liburcu-common.so
%{_libdir}/liburcu-mb.so
%{_libdir}/liburcu-memb.so
%{_libdir}/liburcu-qsbr.so
%{_libdir}/liburcu.so
%{_libdir}/pkgconfig/liburcu*.pc
%doc %{_docdir}/userspace-rcu/README.md
%doc %{_docdir}/userspace-rcu/cds-api.md
%doc %{_docdir}/userspace-rcu/rcu-api.md
%doc %{_docdir}/userspace-rcu/solaris-build.md
%doc %{_docdir}/userspace-rcu/uatomic-api.md
%doc %{_docdir}/userspace-rcu/examples

%changelog
* Mon Dec 21 2026 Alexander Barris <alex@awlsome.com> - 0.15.7-1
- Initial natickOS package of liburcu (liburcu-devel)
