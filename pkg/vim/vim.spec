Name:           vim
Version:        9.2.1569
Release:        1%{?dist}
Summary:        THE Improved vi-compatible text editor
License:        Vim
URL:            https://www.vim.org
Source0:        https://github.com/vim/vim/archive/refs/tags/v%{version}.tar.gz
Source1:        vimrc

BuildRequires:  natick-host-make
BuildRequires:  natick-host-ccache
BuildRequires:  ncurses-devel

%description
VIM (VIsual editor iMproved) is an updated and improved version of the
vi editor.

%prep
%autosetup

%build
export vim_cv_stat_ignores_slash=no
%natick_configure \
    --with-tlib=tinfo \
    --without-wayland \
    --without-x \
    --enable-gpm=no \
    --disable-nls \
    --disable-gui

%make_build \
    VIMRCLOC=%{_sysconfdir}/vim \
    VIMRUNTIMEDIR=%{_datadir}/vim/vim92

%install
%make_install \
    VIMRCLOC=%{_sysconfdir}/vim \
    VIMRUNTIMEDIR=%{_datadir}/vim/vim92

# Make system 'vi' vim
ln -s vim %{buildroot}%{_bindir}/vi

# Install natickOS default vimrc 
install -D -m 0644 %{SOURCE1} %{buildroot}%{_sysconfdir}/vim/vimrc

# --- RPM file fixes --- #
# FIXME: Build picks up build environment's AWK (gawk)
#        Replace that with awk provided by BusyBox
sed -i '1c\#!/usr/bin/awk -f' \
    %{buildroot}%{_datadir}/vim/vim92/tools/mve.awk

# Remove perl scripts and csh scripts, as natickOS isn't packaging Perl (yet) and maybe never csh
rm -f -- \
    %{buildroot}%{_datadir}/vim/vim92/tools/vim132 \
    %{buildroot}%{_datadir}/vim/vim92/tools/efm_filter.pl \
    %{buildroot}%{_datadir}/vim/vim92/tools/efm_perl.pl \
    %{buildroot}%{_datadir}/vim/vim92/tools/pltags.pl \
    %{buildroot}%{_datadir}/vim/vim92/tools/shtags.pl \
    %{buildroot}%{_datadir}/vim/vim92/doc/vim2html.pl

# Remove desktop GUI artifacts (for now)
rm -f -- \
    %{buildroot}%{_mandir}/man1/evim.1 \
    %{buildroot}%{_datadir}/applications/vim.desktop \
    %{buildroot}%{_datadir}/applications/gvim.desktop \
    %{buildroot}%{_datadir}/icons/hicolor/48x48/apps/gvim.png \
    %{buildroot}%{_datadir}/icons/locolor/32x32/apps/gvim.png \
    %{buildroot}%{_datadir}/icons/locolor/16x16/apps/gvim.png

# Remove the optional channel-demo helper (demoserver.py) since Python isn't packaged yet
rm -f -- %{buildroot}%{_datadir}/vim/vim92/tools/demoserver.py

%files
%license LICENSE
%dir %{_sysconfdir}/vim
%config(noreplace) %{_sysconfdir}/vim/vimrc

%{_bindir}/vi
%{_bindir}/vim
%{_bindir}/vimtutor
%{_bindir}/xxd
%{_bindir}/ex
%{_bindir}/view
%{_bindir}/rvim
%{_bindir}/rview
%{_bindir}/vimdiff

%{_datadir}/vim/vim92/

%{_mandir}/man1/vim.1*
%{_mandir}/man1/vimtutor.1*
%{_mandir}/man1/vimdiff.1*
%{_mandir}/man1/xxd.1*
%{_mandir}/man1/ex.1*
%{_mandir}/man1/view.1*
%{_mandir}/man1/rvim.1*
%{_mandir}/man1/rview.1*

%changelog
* Tue Dec 22 2026 Alexander Barris <alex@awlsome.com> - 9.2.1569-1
- Initial natickOS package of vim
