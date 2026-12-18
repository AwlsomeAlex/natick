Name:           ca-certificates
Version:        20261203
Release:        1%{?dist}
Summary:        The Mozilla CA certificate store in PEM format
License:        MPL-2.0
BuildArch:      noarch
URL:            https://curl.se/docs/caextract.html
Source0:        https://curl.se/ca/cacert-2026-12-03.pem

%description
The Mozilla CA certificate store in PEM format

%install
install -D -m 0644 "%{SOURCE0}" \
    "%{buildroot}%{_sysconfdir}/ssl/certs/ca-certificates.crt"
ln -s certs/ca-certificates.crt "%{buildroot}%{_sysconfdir}/ssl/cert.pem"

%files
%{_sysconfdir}/ssl/certs/ca-certificates.crt
%{_sysconfdir}/ssl/cert.pem

%changelog
* Fri Dec 18 2026 Alexander Barris <alex@awlsome.com> - 20261203-1
- Initial natickOS package of ca-certificates
