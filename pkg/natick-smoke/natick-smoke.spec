Name:           natick-smoke
Version:        0.0.1
Release:        1%{?dist}
Summary:        natickOS compiler smoke tests
License:        ISC
URL:            https://github.com/AwlsomeAlex/natick
Source0:        hello.c
Source1:        hello.cpp
Source2:        hello.rs
Source3:        Makefile

BuildRequires:  musl-devel
BuildRequires:  libcxx-devel

%description
natickOS compiler smoke test

# C Smoke Test
%package -n natick-smoke-c
Summary:        natickOS compiler C smoke test

%description -n natick-smoke-c
natickOS compiler C smoke test

# C++ Smoke Test
%package -n natick-smoke-cxx
Summary:        natickOS compiler C++ smoke test

%description -n natick-smoke-cxx
natickOS compiler C++ smoke test

# Rust Smoke Test
#%package -n natick-smoke-rs
#Summary:        natickOS compiler Rust smoke test
#
#%description -n natick-smoke-rs
#natickOS compiler Rust smoke test

%prep
%setup -q -c -T
cp -- "%{SOURCE0}" "%{SOURCE1}" "%{SOURCE2}" "%{SOURCE3}" .

%build
%natick_make_build

%install
%natick_make_destdir install bindir="%{_bindir}"

%files -n natick-smoke-c
%{_bindir}/smoke_c.exe

%files -n natick-smoke-cxx
%{_bindir}/smoke_cxx.exe

#%files -n natick-smoke-rs
#%{_bindir}/smoke_rs.exe

%changelog
* Sat Nov 28 2026 Alexander Barris <alex@awlsome.com> - 0.0.1-1
- Initial natickOS package of natick-smoke (natick-smoke-c, natick-smoke-cxx)
