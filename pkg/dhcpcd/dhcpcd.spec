Name:           dhcpcd
Version:        10.5.3
Release:        2%{?dist}
Summary:        DHCP and DHCPv6 client daemon
License:        BSD-2-Clause
URL:            https://roy.marples.name/projects/dhcpcd
Source0:        https://github.com/NetworkConfiguration/dhcpcd/releases/download/v%{version}/dhcpcd-%{version}.tar.xz
Source1:        dhcpcd.conf

BuildRequires:  natick-host-make
BuildRequires:  natick-host-ccache
BuildRequires:  natick-host-pkg-config
BuildRequires:  linux-headers
BuildRequires:  pkgconfig(libcrypto)
BuildRequires:  pkgconfig(libudev)

Requires:       natick-base

%description
Configures network interfaces using DHCP, DHCPv6, and IPv6 Router Advertisements

%prep
%autosetup -p1

%build
# Keep libpcap disabled: upstream says it lacks a write filter and is
# vulnerable if the application is exploited (BUILDING.md).
# Linux PF_PACKET has no outbound filter. The BPF worker retains its raw
# socket after dropping to dhcpcd; a compromised worker can still transmit
# raw link-layer frames. Privsep limits this to an unprivileged process.
%{?natick_cross:CC="$NATICK_CROSS_TOOLS/cc"} \
    sh ./configure \
    %{?natick_cross:--build="%{natick_build}" --host="$NATICK_TARGET"} \
    --prefix=%{_prefix} --sbindir=%{_sbindir} --libdir=%{_libdir} \
    --sysconfdir=%{_sysconfdir} --libexecdir=%{_libexecdir} \
    --mandir=%{_mandir} --runstatedir=%{_rundir} \
    --dbdir=%{_sharedstatedir}/dhcpcd \
    --without-libpcap --with-openssl --with-udev \
    --privsepuser=dhcpcd

%make_build

%install
%make_install

install -d -m 0755 "%{buildroot}/var/empty/dhcpcd"

install -D -m 0644 "%{SOURCE1}" \
    "%{buildroot}%{_sysconfdir}/finit.d/available/dhcpcd.conf"

%files
%license LICENSE
%dir /var/empty/dhcpcd
%dir %{_sharedstatedir}/dhcpcd
%{_sbindir}/dhcpcd
%config(noreplace) %{_sysconfdir}/dhcpcd.conf
%config(noreplace) %{_sysconfdir}/finit.d/available/dhcpcd.conf
%{_libdir}/dhcpcd/
%{_libexecdir}/dhcpcd-run-hooks
%{_libexecdir}/dhcpcd-hooks/
%{_datadir}/dhcpcd/
%{_mandir}/man5/dhcpcd.conf.5*
%{_mandir}/man8/dhcpcd.8*
%{_mandir}/man8/dhcpcd-run-hooks.8*

%changelog
* Tue Dec 22 2026 Alexander Barris <alex@awlsome.com> - 10.5.3-2
- Enable privilege separation with the dhcpcd account

* Fri Dec 18 2026 Alexander Barris <alex@awlsome.com> - 10.5.3-1
- Update to 10.5.3
- Add dhcpcd finit service

* Sun Nov 29 2026 Alexander Barris <alex@awlsome.com> - 10.5.2-1
- Initial natickOS package of dhcpcd
