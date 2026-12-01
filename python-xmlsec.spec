%undefine _debugsource_packages

Name:		python-xmlsec
Version:	1.3.18
Release:	1
Summary:	Python bindings for the XML Security Library
License:	MIT
Group:		Development/Python
URL:		https://github.com/xmlsec/python-xmlsec
Source0:	xmlsec-%{version}.tar.gz
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	pkgconfig(xmlsec1-openssl)
BuildRequires:	pkgconfig(libxml-2.0)
BuildRequires:	pkgconfig(libxslt)
# xmlsec1.pc links libltdl. The system library is built that way.
BuildRequires:	libltdl-devel
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)
BuildRequires:	python%{pyver}dist(setuptools-scm)
BuildRequires:	python%{pyver}dist(pkgconfig)
BuildRequires:	python%{pyver}dist(lxml)

%description
Python bindings for xmlsec. authentik uses them for SAML signatures.

%prep
%setup -q -n xmlsec-%{version}
# The sdist names its build dependencies but no PEP 517 backend.
# setup.py imports build_support. The legacy backend keeps that directory
# on sys.path. The plain setuptools backend does not.
sed -i '/^\[build-system\]/a build-backend = "setuptools.build_meta:__legacy__"' pyproject.toml
# Core xmlsec loads libxmlsec1-openssl through slibtool's ltdl, which looks
# for a file with no suffix. Link the OpenSSL backend into the module instead.
sed -i "s/pkgconfig.parse('xmlsec1')/pkgconfig.parse('xmlsec1-openssl')/" build_support/build_ext.py
sed -i "/define_macros.extend(config\['define_macros'\])/a\\
            ext.define_macros.append(('XMLSEC_NO_CRYPTO_DYNAMIC_LOADING', '1'))" build_support/build_ext.py

%build -p
export SETUPTOOLS_SCM_PRETEND_VERSION=%{version}

%files
%license LICENSE
%doc README.md
%{python_sitearch}/xmlsec
%{python_sitearch}/xmlsec*.so
%{python_sitearch}/xmlsec-%{version}.dist-info
