Name:           mandoc
Version:        1.14.6
Release:        1%{?dist}
Summary:        The mandoc Unix manpage compiler toolset
License:        ISC AND BSD-2-Clause AND BSD-3-Clause
URL:            https://mandoc.bsd.lv/
Source0:        https://mandoc.bsd.lv/snapshots/mandoc-%{version}.tar.gz

BuildRequires:  natick-host-make
BuildRequires:  natick-host-ccache
BuildRequires:  zlib-devel

Requires:       busybox

%description
mandoc is a suite of tools compiling mdoc, the roff macro language of choice for BSD manual pages, and man, the predominant language of Linux and historical Unix manuals.

It is small, ISO C, ISC-licensed, and quite fast.
The main component of the toolset is the mandoc utility program, based on the libmandoc validating compiler, to format output for UTF-8 and ASCII Unix terminals, HTML 5, and markdown.

%prep
%autosetup

%build
%if %{defined natick_cross}
mandoc_cc="$NATICK_CROSS_TOOLS/cc"
%else
mandoc_cc="$CC"
%endif

cat > configure.local <<EOF
CC="$mandoc_cc"
AR="$AR"
CFLAGS="%{natick_cflags}"
LDFLAGS="%{natick_ldflags}"

PREFIX="%{_prefix}"
BINDIR="%{_bindir}"
SBINDIR="%{_sbindir}"
MANDIR="%{_mandir}"

MANPATH_DEFAULT="%{_mandir}"
MANPATH_BASE="%{_mandir}"
BINM_PAGER=less
HAVE_LESS_T=0

HAVE_WCHAR=1
HAVE_ENDIAN=1
HAVE_NANOSLEEP=1
UTF8_LOCALE=C.UTF-8
EOF

./configure
%natick_make_build

%install
%natick_make_destdir install INSTALL="%{__install} -p"

%files
%license LICENSE
%{_bindir}/apropos
%{_bindir}/demandoc
%{_bindir}/man
%{_bindir}/mandoc
%{_bindir}/soelim
%{_bindir}/whatis
%{_sbindir}/makewhatis
%{_mandir}/man1/apropos.1*
%{_mandir}/man1/demandoc.1*
%{_mandir}/man1/man.1*
%{_mandir}/man1/mandoc.1*
%{_mandir}/man1/soelim.1*
%{_mandir}/man1/whatis.1*
%{_mandir}/man5/man.conf.5*
%{_mandir}/man5/mandoc.db.5*
%{_mandir}/man7/eqn.7*
%{_mandir}/man7/man.7*
%{_mandir}/man7/mandoc_char.7*
%{_mandir}/man7/mdoc.7*
%{_mandir}/man7/roff.7*
%{_mandir}/man7/tbl.7*
%{_mandir}/man8/makewhatis.8*

%changelog
* Tue Dec 22 2026 Alexander Barris <alex@awlsome.com> - 1.14.6-1
- Initial natickOS package of mandoc
