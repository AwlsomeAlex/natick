Name:           llvm-runtimes
Version:        23.1.8
Release:        1%{?dist}
Summary:        LLVM C++ runtime libraries
License:        Apache-2.0 WITH LLVM-exception
URL:            https://llvm.org/
Source0:        https://github.com/llvm/llvm-project/releases/download/llvmorg-%{version}/llvm-project-%{version}.src.tar.xz

BuildRequires:  natick-host-cmake
BuildRequires:  natick-host-ccache
BuildRequires:  natick-host-ninja
BuildRequires:  natick-host-pkg-config
BuildRequires:  musl-devel
BuildRequires:  linux-headers

%description
LLVM C++ standard library, C++ ABI library, and stack unwinding runtime.

# LLVM C++ Standard Library
%package -n libcxx
Summary:        LLVM C++ standard library

%description -n libcxx
LLVM implementation of the C++ standard library.

%package -n libcxx-devel
Summary:        LLVM C++ development files
Requires:       libcxx%{?_isa} = %{version}-%{release}
Requires:       libcxxabi-devel%{?_isa} = %{version}-%{release}
Requires:       libunwind-devel%{?_isa} = %{version}-%{release}

%description -n libcxx-devel
Headers and linker files for LLVM libc++.

# LLVM C++ ABI Library
%package -n libcxxabi
Summary:        LLVM C++ ABI library

%description -n libcxxabi
LLVM implementation of the C++ ABI library.

%package -n libcxxabi-devel
Summary:        LLVM C++ ABI development files
Requires:       libcxxabi%{?_isa} = %{version}-%{release}

%description -n libcxxabi-devel
Headers and linker files for LLVM libc++ ABI.

# LLVM unwind Library
%package -n libunwind
Summary:        LLVM unwind library

%description -n libunwind
LLVM implementation of the unwind library.

%package -n libunwind-devel
Summary:        LLVM unwind development files
Requires:       libunwind%{?_isa} = %{version}-%{release}

%description -n libunwind-devel
Headers and linker files for LLVM unwind.

%prep
%autosetup -n llvm-project-%{version}.src

%build
cd runtimes
link_flags="${LDFLAGS:+$LDFLAGS }--rtlib=compiler-rt --unwindlib=none"
%natick_cmake \
    -DLLVM_ENABLE_RUNTIMES="libunwind;libcxxabi;libcxx" \
    -DLLVM_ENABLE_PER_TARGET_RUNTIME_DIR=OFF \
    -DCMAKE_CXX_FLAGS="${CXXFLAGS:+$CXXFLAGS }-nostdlib++" \
    -DCMAKE_EXE_LINKER_FLAGS="$link_flags" \
    -DCMAKE_SHARED_LINKER_FLAGS="$link_flags" \
    -DCMAKE_MODULE_LINKER_FLAGS="$link_flags" \
    -DLIBCXX_HAS_MUSL_LIBC=ON \
    -DLIBCXX_HARDENING_MODE=fast \
    -DLIBCXX_CXX_ABI=libcxxabi \
    -DLIBCXX_USE_COMPILER_RT=ON \
    -DLIBCXX_INSTALL_MODULES=OFF \
    -DLIBCXXABI_USE_COMPILER_RT=ON \
    -DLIBCXXABI_USE_LLVM_UNWINDER=ON \
    -DLIBUNWIND_USE_COMPILER_RT=ON \
    -DLIBCXX_ENABLE_SHARED=ON \
    -DLIBCXX_ENABLE_STATIC=OFF \
    -DLIBCXXABI_ENABLE_SHARED=ON \
    -DLIBCXXABI_ENABLE_STATIC=OFF \
    -DLIBUNWIND_ENABLE_SHARED=ON \
    -DLIBUNWIND_ENABLE_STATIC=OFF \
    -DLIBCXX_INCLUDE_TESTS=OFF \
    -DLIBCXX_INCLUDE_BENCHMARKS=OFF \
    -DLIBCXXABI_INCLUDE_TESTS=OFF \
    -DLIBUNWIND_INCLUDE_TESTS=OFF

%natick_cmake_build

%install
cd runtimes
%natick_cmake_install

# Remove libc++experimental static library
rm -f -- "%{buildroot}%{_libdir}/libc++experimental.a"

%files -n libcxx
%license libcxx/LICENSE.TXT
%{_libdir}/libc++.so.1*

%files -n libcxx-devel
%{_includedir}/c++/v1/
%exclude %{_includedir}/c++/v1/cxxabi.h
%exclude %{_includedir}/c++/v1/__cxxabi_config.h
%{_libdir}/libc++.so

%files -n libcxxabi
%license libcxxabi/LICENSE.TXT
%{_libdir}/libc++abi.so.1*

%files -n libcxxabi-devel
%{_includedir}/c++/v1/cxxabi.h
%{_includedir}/c++/v1/__cxxabi_config.h
%{_libdir}/libc++abi.so

%files -n libunwind
%license libunwind/LICENSE.TXT
%{_libdir}/libunwind.so.1*

%files -n libunwind-devel
%{_includedir}/__libunwind_config.h
%{_includedir}/libunwind.h
%{_includedir}/libunwind.modulemap
%{_includedir}/mach-o/compact_unwind_encoding.h
%{_includedir}/unwind_arm_ehabi.h
%{_includedir}/unwind_itanium.h
%{_includedir}/unwind.h
%{_libdir}/libunwind.so

%changelog
* Wed Dec 16 2026 Alexander Barris <alex@awlsome.com> - 23.1.8-1
- Update to 23.1.8
- Enable libc++ hardening (fast mode)

* Sat Nov 28 2026 Alexander Barris <alex@awlsome.com> - 23.1.6-1
- Initial natickOS package of llvm-runtimes (libcxx, libcxx-devel, libcxxabi, libcxxabi-devel, libunwind, libunwind-devel)
