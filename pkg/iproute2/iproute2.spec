Name:           iproute2
Version:        7.3.0
Release:        1%{?dist}
Summary:        Linux network configuration and socket inspection tools
License:        GPL-2.0-or-later
URL:            https://git.kernel.org/pub/scm/network/iproute2/iproute2.git
Source0:        https://kernel.org/pub/linux/utils/net/iproute2/iproute2-%{version}.tar.xz

BuildRequires:  natick-host-bison
BuildRequires:  natick-host-ccache
BuildRequires:  natick-host-make
BuildRequires:  natick-host-pkg-config
BuildRequires:  libcap-devel
BuildRequires:  libmnl-devel

%description
Provides ip and bridge for configuring links, addresses, routes, and bridges; provides ss for inspecting sockets.

%prep
%autosetup

%build
%{?natick_cross:CC="$NATICK_CROSS_TOOLS/cc"} \
    sh ./configure --prefix=%{_prefix} --libdir=%{_libdir} --libbpf_force=off

# Not building arpd (HAVE_BERKELEY_DB=n) nor tc/netem
%natick_make_build SUBDIRS="lib ip bridge misc" \
    HAVE_BERKELEY_DB=n SBINDIR=%{_sbindir}

# manpages (man8) has its own build path for whatever reason
%make_build -C man/man8 all \
    NETNS_ETC_DIR=%{_sysconfdir}/netns NETNS_RUN_DIR=/var/run/netns \
    CONF_ETC_DIR=%{_sysconfdir}/iproute2 CONF_USR_DIR=%{_datadir}/iproute2

%install
# Install 'ip', 'bridge' and 'ss' utilities
install -d "%{buildroot}%{_sbindir}" "%{buildroot}%{_datadir}/iproute2"
install -m 0755 ip/ip bridge/bridge misc/ss "%{buildroot}%{_sbindir}/"

# Install iproute2 configuration data
install -m 0644 etc/iproute2/{group,nl_protos,rt_dsfield,rt_protos,rt_realms,rt_scopes,rt_tables} \
    "%{buildroot}%{_datadir}/iproute2/"

# Install manpages
install -d "%{buildroot}%{_mandir}/man8"
install -m 0644 man/man8/ip.8 man/man8/ip-*.8 \
    man/man8/bridge.8 man/man8/ss.8 "%{buildroot}%{_mandir}/man8/"

%files
%license COPYING
%{_sbindir}/ip
%{_sbindir}/bridge
%{_sbindir}/ss
%{_datadir}/iproute2/
%{_mandir}/man8/ip.8*
%{_mandir}/man8/ip-*.8*
%{_mandir}/man8/bridge.8*
%{_mandir}/man8/ss.8*

%changelog
* Sun Nov 29 2026 Alexander Barris <alex@awlsome.com> - 7.3.0-1
- Initial natickOS package of iproute2
