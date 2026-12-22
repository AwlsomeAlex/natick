Name:           libinih
Version:        63
Release:        1%{?dist}
Summary:        Simple .INI file parser
License:        BSD-3-Clause
URL:            https://github.com/benhoyt/inih
Source0:        https://github.com/benhoyt/inih/archive/r%{version}/inih-r%{version}.tar.gz

BuildRequires:  natick-host-meson
BuildRequires:  natick-host-ninja
BuildRequires:  natick-host-pkg-config
BuildRequires:  natick-host-ccache

%description
inih (INI Not Invented Here) is a simple .INI file parser written in C. It's only a couple of pages of code, and it was designed to be small and simple, so it's good for embedded systems. It's also more or less compatible with Python's ConfigParser style of .INI files, including RFC 822-style multi-line syntax and name: value entries.

%package devel
Summary:        Development files for libinih
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
Headers, the linker symlink, and pkg-config metadata for libinih.

%prep
%autosetup -n inih-r%{version}

%build
# natickOS is not packaging the C++ libINIReader library
%natick_meson \
    -Dwith_INIReader=false

%natick_meson_build

%install
%natick_meson_install

%files
%license LICENSE.txt
%{_libdir}/libinih.so.0*

%files devel
%{_includedir}/ini.h
%{_libdir}/libinih.so
%{_libdir}/pkgconfig/inih.pc

%changelog
* Mon Dec 21 2026 Alexander Barris <alex@awlsome.com> - 63-1
- Initial natickOS package of libinih (libinih-devel)
