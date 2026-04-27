%bcond_with 32bit

Name:           libXdmcp
Version:        1.1.5
Release:        1%{?dist}
Summary:        Library for managing the X Display Manager Control Protocol
Summary(ru):    Библиотека для управления протоколом дисплейного менеджера X
License:        MIT
URL:            http://www.x.org/
Source0:        http://www.x.org/pub/individual/lib/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  proto

%description
libXdmcp provides functions for working with the X Display Manager Control
Protocol (XDMCP), which is used to manage remote displays in X Window System
environments. It is required for implementing remote login and session
management features.

%description -l ru
Библиотека Xdmcp предоставляет функции для работы с протоколом X Display Manager
Control Protocol (XDMCP), который используется для управления удаленными
дисплеями в системах X Window. Эта библиотека необходима для реализации функций
удаленного доступа и управления сеансами в графических средах.

%package devel
Summary:        Development files for the Xdmcp library
Summary(ru):    Файлы для разработки библиотеки Xdmcp
Requires:       %{name} = %{version}-%{release}
Requires:       proto

%description -n %{name}-devel
This package contains header files, pkg-config metadata, and other development
components needed to build applications using libXdmcp.

%description -l ru -n %{name}-devel
Библиотеки и заголовочные файлы для разработки приложений, использующих X
Display Manager Control Protocol (XDMCP). Этот пакет необходим для компиляции
программ, которые требуют функциональность XDMCP.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -p1

%build
mkdir -pv build64
pushd build64
%configure64 --disable-static
%make_build
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
%configure32 --disable-static
%make_build
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif

find %{buildroot} -name '*.la' -delete

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%defattr(-,root,root)
%{_libdir}/libXdmcp.so.*

%files devel
%defattr(-,root,root)
%{_docdir}/*
%{_includedir}/*
%{_libdir}/*.so
%{_libdir}/pkgconfig

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 1.1.5-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
