#
# Conditional build:
%bcond_without	tests	# unit tests

Summary:	Topological sort algorithm
Summary(pl.UTF-8):	Algorytm sortowania topologicznego
Name:		python3-toposort
Version:	1.10
Release:	1
License:	Apache v2.0
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/toposort/
Source0:	https://files.pythonhosted.org/packages/source/t/toposort/toposort-%{version}.tar.gz
# Source0-md5:	aa56521a8c7fddfac4055cca20eeb268
URL:		https://pypi.org/project/toposort/
BuildRequires:	python3-build
BuildRequires:	python3-installer
BuildRequires:	python3-modules >= 1:3.8
BuildRequires:	python3-wheel
BuildRequires:	python3-setuptools >= 1:42
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 2.045
Requires:	python3-modules >= 1:3.8
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
This module implements a topological sort algorithm.

Topological sort (topsort, toposort) or topological ordering of a
directed graph is a linear ordering of its vertices such that for
every directed edge uv from vertex u to vertex v, u comes before v in
the ordering.

%description -l pl.UTF-8
Ten moduł implementuje algorytm sortowania topologicznego.

Sortowanie topologiczne (topsort, toposort), inaczej porządek
topologiczny grafu skierowanego to porządek liniowy wierzchołków tego
grafu taki, że dla każdej skierowanej krawędzi uv od wierzchołka u do
wierzchołka v, u występuje przed v.

%prep
%setup -q -n toposort-%{version}

%build
%py3_build_pyproject

%if %{with tests}
%{__make} test
#PYTHONPATH=$(pwd)/src:$(pwd)/test \
#%{__python3} -m test.test_toposort
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install_pyproject

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc CHANGES.txt NOTICE README.md
%{py3_sitescriptdir}/toposort.py
%{py3_sitescriptdir}/__pycache__/toposort.cpython-*.py[co]
%{py3_sitescriptdir}/toposort-%{version}.dist-info
