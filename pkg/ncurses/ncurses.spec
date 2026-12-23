Name:           ncurses
Version:        6.6
Release:        1%{?dist}
Summary:        Terminal-independent screen handling and terminfo tools
License:        MIT
URL:            https://invisible-island.net/ncurses/ncurses.html
Source0:        https://invisible-island.net/archives/ncurses/ncurses-%{version}.tar.gz

BuildRequires:  natick-host-make
BuildRequires:  natick-host-ccache
BuildRequires:  natick-host-pkg-config
# NOTE: EL10 host ncurses 6.4 tic built ncurses 6.6 terminfo fine; ymmv
BuildRequires:  natick-host-tic

%description
ncurses provides terminal-independent libraries for full-screen TUIs, including curses, form, menu, and panel APIs.

It also provides a terminfo database and utilities to compile, inspect, and query terminal descriptions.

%package libs
Summary:        Runtime libraries for ncurses

%description libs
Shared libraries for terminal-independent text interfaces, including the wide-character curses, form, menu, and panel APIs, and the terminfo library.

%package devel
Summary:        Development files for ncurses
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description devel
Headers, the linker symlink, and pkg-config metadata for ncurses.

%prep
%autosetup

%build
%natick_configure \
    --with-shared \
    --without-normal \
    --without-debug \
    --with-termlib=tinfo \
    --enable-pc-files \
    --with-pkg-config-libdir=%{_libdir}/pkgconfig \
    --without-ada \
    --without-cxx-binding \
    --without-tests

%make_build

%install
%make_install

%files
%license COPYING
%{_bindir}/captoinfo
%{_bindir}/clear
%{_bindir}/infocmp
%{_bindir}/infotocap
%{_bindir}/reset
%{_bindir}/tabs
%{_bindir}/tic
%{_bindir}/toe
%{_bindir}/tput
%{_bindir}/tset
%{_libdir}/terminfo
%{_datadir}/tabset/
%{_datadir}/terminfo/
%{_mandir}/man1/captoinfo.1m*
%{_mandir}/man1/clear.1*
%{_mandir}/man1/infocmp.1*
%{_mandir}/man1/infotocap.1*
%{_mandir}/man1/reset.1*
%{_mandir}/man1/tabs.1*
%{_mandir}/man1/tic.1m*
%{_mandir}/man1/toe.1*
%{_mandir}/man1/tput.1*
%{_mandir}/man1/tset.1*
%{_mandir}/man5/scr_dump.5*
%{_mandir}/man5/term.5*
%{_mandir}/man5/terminfo.5*
%{_mandir}/man5/user_caps.5*
%{_mandir}/man7/term.7*

%files libs
%license COPYING
%{_libdir}/libformw.so.6*
%{_libdir}/libmenuw.so.6*
%{_libdir}/libncursesw.so.6*
%{_libdir}/libpanelw.so.6*
%{_libdir}/libtinfo.so.6*

%files devel
%license COPYING
%{_bindir}/ncursesw6-config
%{_includedir}/curses.h
%{_includedir}/eti.h
%{_includedir}/form.h
%{_includedir}/menu.h
%{_includedir}/ncurses.h
%{_includedir}/ncurses_dll.h
%{_includedir}/panel.h
%{_includedir}/term.h
%{_includedir}/term_entry.h
%{_includedir}/termcap.h
%{_includedir}/unctrl.h
%{_libdir}/libformw.so
%{_libdir}/libmenuw.so
%{_libdir}/libncursesw.so
%{_libdir}/libpanelw.so
%{_libdir}/libtinfo.so
%{_libdir}/pkgconfig/formw.pc
%{_libdir}/pkgconfig/menuw.pc
%{_libdir}/pkgconfig/ncursesw.pc
%{_libdir}/pkgconfig/panelw.pc
%{_libdir}/pkgconfig/tinfo.pc
%{_mandir}/man1/ncursesw6-config.1*
%{_mandir}/man3/*

%changelog
* Tue Dec 22 2026 Alexander Barris <alex@awlsome.com> - 6.6-1
- Initial natickOS package of ncurses (ncurses-libs, ncurses-devel)
