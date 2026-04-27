%global systemd_units              tinysparql-xdg-portal-3.service
%global tracker_obsoletes_version  3.8

# RU: Опции сборки
# EN: Build options
%bcond_without libstemmer

# RU: Фильтр provides для приватных модулей (если появятся в будущем)
# EN: Provides filter for private modules (if any appear in the future)
%global __provides_exclude_from    ^%{_libdir}/tinysparql-3.0

Name:           tinysparql
Version:        3.9.2
Release:        1%{?dist}
Summary:        Desktop-neutral metadata database and search tool
Summary(ru):    Нейтральная к рабочему окружению БД метаданных и поиск
License:        GPL-2.0-or-later
URL:            https://gnome.pages.gitlab.gnome.org/tinysparql/
Source0:        https://download.gnome.org/sources/tinysparql/3.9/tinysparql-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  asciidoc
BuildRequires:  gcc
BuildRequires:  gettext
BuildRequires:  gi-docgen
BuildRequires:  meson
BuildRequires:  python3-gobject-introspection
BuildRequires:  systemd-rpm-macros
BuildRequires:  vala
BuildRequires:  /usr/bin/dbus-run-session
%if %{with libstemmer}
BuildRequires:  libstemmer-devel
%endif
BuildRequires:  pkgconfig(avahi-glib)
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(gobject-introspection-1.0)
BuildRequires:  pkgconfig(icu-i18n)
BuildRequires:  pkgconfig(icu-uc)
BuildRequires:  pkgconfig(json-glib-1.0)
BuildRequires:  pkgconfig(libsoup-3.0)
BuildRequires:  pkgconfig(libxml-2.0)
BuildRequires:  pkgconfig(sqlite3)

# RU: Совместимость с прежним именованием
# EN: Compatibility with legacy naming
Obsoletes:      tracker < %{tracker_obsoletes_version}
Provides:       tracker = %{version}-%{release}
Provides:       tracker%{?_isa} = %{version}-%{release}

Requires:       libtinysparql%{?_isa} = %{version}-%{release}

%description
Tinysparql is a desktop-neutral object and metadata database with search
capabilities. It provides a flexible store for entities and their properties,
tags/keywords, and links between objects, including file-based objects.

Metadata indexers are provided by the localsearch package.

%description -l ru
Tinysparql — нейтральная к рабочему окружению объектная база данных и база
метаданных с возможностями поиска. Она предоставляет гибкое хранилище сущностей
и их свойств, тегов/ключевых слов и связей между объектами, включая файловые
объекты.

Индексаторы метаданных предоставляются пакетом localsearch.

%package -n libtinysparql
Summary:        Libtinysparql library
Summary(ru):    Библиотека libtinysparql
License:        LGPL-2.1-or-later

Obsoletes:      libtracker-sparql < %{tracker_obsoletes_version}
Provides:       libtracker-sparql = %{version}-%{release}
Provides:       libtracker-sparql%{?_isa} = %{version}-%{release}

%description -n libtinysparql
This package contains the libtinysparql shared library.

%description -l ru -n libtinysparql
Пакет содержит разделяемую библиотеку libtinysparql.

%package devel
Summary:        Development files for %{name}
Summary(ru):    Файлы для разработки %{name}
License:        LGPL-2.1-or-later
Requires:       libtinysparql%{?_isa} = %{version}-%{release}
Obsoletes:      tracker-devel < %{tracker_obsoletes_version}

%description -n %{name}-devel
Headers, pkg-config files, GIR/Vala metadata and development symlinks for
building applications that use %{name}.

%description -l ru -n %{name}-devel
Заголовки, pkg-config, метаданные GIR/Vala и symlink’и для разработки приложений,
использующих %{name}.

%package doc
Summary:        Documentation for %{name}
Summary(ru):    Документация для %{name}
BuildArch:      noarch
License:        LicenceRef-Fedora-Public-Domain AND LGPL-2.1-or-later AND GPL-2.0-or-later

%description -n %{name}-doc
This package contains the documentation for %{name}.

%description -l ru -n %{name}-doc
Пакет содержит документацию для %{name}.

%prep
%autosetup -p1

%build
%meson \
    -Dunicode_support=icu \
    -Dsystemd_user_services_dir=%{_userunitdir} \
%if %{without libstemmer}
    -Dstemmer=disabled \
%endif
    %{nil}
%meson_build

%install
%meson_install
%find_lang tinysparql3

%post
%systemd_user_post %{systemd_units}

%preun
%systemd_user_preun %{systemd_units}

%postun
%systemd_user_postun_with_restart %{systemd_units}

%files -f tinysparql3.lang
%license COPYING COPYING.GPL
%doc AUTHORS NEWS README.md
%{_bindir}/tinysparql
%{_libexecdir}/tinysparql-sql
%{_libexecdir}/tinysparql-xdg-portal-3
%{_datadir}/dbus-1/services/org.freedesktop.portal.Tracker.service
%{_mandir}/man1/tinysparql*.1*
%{_userunitdir}/tinysparql-xdg-portal-3.service
%{_datadir}/bash-completion/completions/tinysparql

%files -n libtinysparql
%license COPYING COPYING.LGPL
%{_libdir}/girepository-1.0/Tracker-3.0.typelib
%{_libdir}/girepository-1.0/Tsparql-3.0.typelib
%{_libdir}/libtinysparql-3.0.so.0*
%{_libdir}/libtracker-sparql-3.0.so.0*
%{_libdir}/tinysparql-3.0/

%post -n libtinysparql -p /sbin/ldconfig
%postun -n libtinysparql -p /sbin/ldconfig

%files devel
%license COPYING COPYING.LGPL
%{_includedir}/tinysparql-3.0/
%{_libdir}/libtinysparql-3.0.so
%{_libdir}/libtracker-sparql-3.0.so
%{_libdir}/pkgconfig/tinysparql-3.0.pc
%{_libdir}/pkgconfig/tracker-sparql-3.0.pc
%{_datadir}/vala/vapi/tinysparql-3.0.deps
%{_datadir}/vala/vapi/tinysparql-3.0.vapi
%{_datadir}/gir-1.0/Tracker-3.0.gir
%{_datadir}/gir-1.0/Tsparql-3.0.gir
%{_datadir}/vala/vapi/tracker-sparql-3.0.deps
%{_datadir}/vala/vapi/tracker-sparql-3.0.vapi

%files doc
%license docs/reference/COPYING
%{_docdir}/Tsparql-3.0/

%changelog
* Wed Jan 28 2026 NiceOS Team <niceos@ncsgp.ru> - 3.9.2-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
