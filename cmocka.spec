#
# Conditional build:
%bcond_without	tests	# unit tests

Summary:	Fork of Google's cmockery unit testing framework
Summary(pl.UTF-8):	Odgałęzienie szkieletu testów jednostkowych cmockery Google'a
Name:		cmocka
Version:	2.0.2
Release:	1
License:	Apache v2.0
Group:		Libraries
Source0:	https://cmocka.org/files/2.0/%{name}-%{version}.tar.xz
# Source0-md5:	5f80f0aa5494ecf36bdedb3bc659dba9
URL:		https://cmocka.org/
BuildRequires:	cmake >= 3.13.0
BuildRequires:	rpmbuild(macros) >= 2.047
BuildRequires:	tar >= 1:1.22
BuildRequires:	xz
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
cmocka is a fork for Google's cmockery unit testing framework
(<https://github.com/google/cmockery>) to fix bugs and support it in
future.

%description -l pl.UTF-8
cmocka to odgałęzienie szkieletu testów jednostkowych cmockery
Google'a (<https://github.com/google/cmockery>) mające na celu
poprawienie błędów i wsparcie w przyszłości.

%package devel
Summary:	Development files for cmocka framework
Summary(pl.UTF-8):	Pliki programistyczne szkieletu cmocka
Group:		Development/Libraries
Requires:	%{name}%{?_isa} = %{version}-%{release}

%description devel
Development files for cmocka framework.

%description devel -l pl.UTF-8
Pliki programistyczne szkieletu cmocka.

%prep
%setup -q

%build
%cmake -B build \
	-DUNIT_TESTING=%{__ON_OFF tests}

%{__make} -C build

%if %{with tests}
cd build
ctest --output-on-failure
%endif

%install
rm -rf $RPM_BUILD_ROOT

%{__make} -C build install \
	DESTDIR=$RPM_BUILD_ROOT

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc AUTHORS CHANGELOG.md README.md
%{_libdir}/libcmocka.so.*.*.*
%ghost %{_libdir}/libcmocka.so.0

%files devel
%defattr(644,root,root,755)
%{_libdir}/libcmocka.so
%{_includedir}/cmocka.h
%{_includedir}/cmocka_pbc.h
%{_includedir}/cmocka_version.h
%{_pkgconfigdir}/cmocka.pc
%{_libdir}/cmake/cmocka
