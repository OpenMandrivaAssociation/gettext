# gettext is used by wine and some of its dependencies
%ifarch %{x86_64}
%bcond_without compat32
%endif
%global optflags %{optflags} -Wno-incompatible-function-pointer-types
# Workaround for libtool relink bug
%if %{cross_compiling}
%define prefer_gcc 1
%endif

%define intl_major 8
%define extpo_major 0
%define major 0
%define oldlibintl %mklibname intl %{intl_major}
%define oldlibasprintf %mklibname asprintf %{major}
%define oldlibgettextpo %mklibname gettextpo %{extpo_major}
%define oldlibgettextmisc %mklibname gettextmisc
%define libintl %mklibname intl
%define libasprintf %mklibname asprintf
%define libgettextpo %mklibname gettextpo
%define libgettextmisc %mklibname gettextmisc
%define devname %mklibname gettext -d
%define oldlib32intl %mklib32name intl %{intl_major}
%define oldlib32asprintf %mklib32name asprintf %{major}
%define oldlib32gettextpo %mklib32name gettextpo %{extpo_major}
%define oldlib32gettextmisc %mklib32name gettextmisc
%define lib32intl %mklib32name intl
%define lib32asprintf %mklib32name asprintf
%define lib32gettextpo %mklib32name gettextpo
%define lib32gettextmisc %mklib32name gettextmisc
%define dev32name %mklib32name gettext -d
%define _disable_rebuild_configure 1
%define libtextstyle %mklibname textstyle
%define devtextstyle %mklibname -d textstyle
%define lib32textstyle %mklib32name textstyle
%define dev32textstyle %mklib32name -d textstyle

# (tpg) optimize it a bit
%ifnarch %{riscv}
%global optflags %{optflags} -O3
%endif

%bcond_with check
%bcond_with java
%bcond_with csharp
%bcond_without emacs

Summary:	GNU libraries and utilities for producing multi-lingual messages
Name:		gettext
Version:	1.0
Release:	2
License:	GPLv3+ and LGPLv2+
Group:		System/Internationalization
Url:		https://www.gnu.org/software/gettext/
Source0:	https://ftp.gnu.org/pub/gnu/gettext/%{name}-%{version}.tar.xz
Source2:	po-mode-init.el
Source100:	%{name}.rpmlintrc
Patch1:		gettext-0.20.1-unescaped-left-brace.patch
Patch2:		0001-Backport-libcroco-upstream-merge-request-parser-limi.patch
#Patch3:		gettext-0.22.3-clang.patch

# Arch Linux patches
#Patch4:		https://gitlab.archlinux.org/archlinux/packaging/packages/gettext/-/raw/main/gettext-0.22-disable-libtextstyle.patch

# (tpg) Fedora patches
Patch5:		gettext-0.21.1-covscan.patch

BuildRequires:	autoconf
BuildRequires:	automake
BuildRequires:	libtool-base
BuildRequires:	make
BuildRequires:	wget
BuildRequires:	bison
BuildRequires:	chrpath
BuildRequires:	flex
BuildRequires:	texinfo
BuildRequires:	pkgconfig(libacl)
BuildRequires:	gomp-devel
BuildRequires:	pkgconfig(libunistring)
BuildRequires:	pkgconfig(ncursesw)
BuildRequires:	pkgconfig(libxml-2.0)
BuildRequires:	pkgconfig(glib-2.0)
BuildRequires:	texlive-dvips.bin
BuildRequires:	slibtool
# Needed to make sure gettext realizes we have
# a working iconv()
BuildRequires:	locales-extra-charsets
%if %{with compat32}
BuildRequires:	devel(libunistring)
BuildRequires:	devel(libncursesw)
BuildRequires:	devel(libglib-2.0)
BuildRequires:	devel(libxml2)
BuildRequires:	libc6
%endif
%if %with check
# test suite
BuildRequires:	locales-fa
BuildRequires:	locales-fr
BuildRequires:	locales-ja
BuildRequires:	locales-zh
%endif
%if %{with csharp}
# (Abel) we pick mono here, though pnet can be used as well.
BuildRequires:	mono
%endif
%if %with java
BuildRequires:	jdk-current
%endif
Requires:	%{name}-base = %{EVRD}
Requires:	%{libgettextmisc} = %{EVRD}

%description
The GNU gettext package provides a set of tools and documentation for producing
multi-lingual messages in programs. Tools include a set of conventions about
how programs should be written to support message catalogs, a directory and
file naming organization for the message catalogs, a runtime library which
supports the retrieval of translated messages, and stand-alone programs for
handling the translatable and the already translated strings. Gettext provides
an easy to use library and tools for creating, using, and modifying natural
language catalogs and is a powerful and simple method for internationalizing
programs.

If you would like to internationalize or incorporate multi-lingual messages
into programs that you're developing, you should install gettext.

Build Option:
--with csharp          Enables C# support in gettext
--without java         Disables Java support in gettext

%package -n %{libintl}
Summary:	Basic libintl library for internationalization
Group:		System/Libraries
License:	LGPL
%rename %{oldlibintl}

%description -n %{libintl}
This package contains the libintl library, which is important for
system internationalization.

%package -n %{libasprintf}
Summary:	%{name} libasprintf needed by %{name} utilities
Group:		System/Libraries
License:	LGPL
%rename %{oldlibasprintf}

%description -n %{libasprintf}
This package contains libasprintf shared library.

%package -n %{libgettextpo}
Summary:	%{name} libgettextpo needed by %{name} utilities
Group:		System/Libraries
License:	LGPL
%rename %{oldlibgettextpo}

%description -n %{libgettextpo}
This package contains libgettextpo shared library.

%package -n %{libgettextmisc}
Summary:	Other %{name} libraries needed by %{name} utilities
Group:		System/Libraries
License:	LGPL
%rename %{oldlibgettextmisc}

%description -n %{libgettextmisc}
This package contains all other libraries used by %{name} utilities,
and are not very widely used outside %{name}.

%if %{with compat32}
%package -n %{lib32intl}
Summary:	Basic libintl library for internationalization (32-bit)
Group:		System/Libraries
License:	LGPL
Provides:	libintl = %{EVRD}
%rename %{oldlib32intl}

%description -n %{lib32intl}
This package contains the libintl library, which is important for
system internationalization.

%package -n %{lib32asprintf}
Summary:	%{name} libasprintf needed by %{name} utilities (32-bit)
Group:		System/Libraries
License:	LGPL
%rename %{oldlib32asprintf}

%description -n %{lib32asprintf}
This package contains libasprintf shared library.

%package -n %{lib32gettextpo}
Summary:	%{name} libgettextpo needed by %{name} utilities (32-bit)
Group:		System/Libraries
License:	LGPL
%rename %{oldlib32gettextpo}

%description -n %{lib32gettextpo}
This package contains libgettextpo shared library.

%package -n %{lib32gettextmisc}
Summary:	Other %{name} libraries needed by %{name} utilities (32-bit)
Group:		System/Libraries
License:	LGPL
%rename %{oldlib32gettextmisc}

%description -n %{lib32gettextmisc}
This package contains all other libraries used by %{name} utilities,
and are not very widely used outside %{name}.

%package -n %{dev32name}
Summary:	Development files for %{name} (32-bit)
Group:		Development/C
License:	LGPL
Requires:	%{devname} = %{EVRD}
Requires:	%{lib32gettextpo} = %{EVRD}
Requires:	%{lib32asprintf} = %{EVRD}
Requires:	%{lib32gettextmisc} = %{EVRD}
Requires:	%{lib32intl} = %{EVRD}

%description -n %{dev32name}
This package contains all development related files necessary for
developing or compiling applications/libraries that needs
internationalization capability. You also need this package if you
want to add gettext support for your project.
%endif

%package -n %{devname}
Summary:	Development files for %{name}
Group:		Development/C
License:	LGPL
Requires:	%{name} = %{EVRD}
Requires:	%{libgettextpo} = %{EVRD}
Requires:	%{libasprintf} = %{EVRD}
Requires:	%{libgettextmisc} = %{EVRD}
Requires:	%{libintl} = %{EVRD}
# (tpg) autopoint requires cmp
Requires:	diffutils
%rename		%{name}-devel

%description -n %{devname}
This package contains all development related files necessary for
developing or compiling applications/libraries that needs
internationalization capability. You also need this package if you
want to add gettext support for your project.

%package base
Summary:	Basic binary for showing translation of textual messages
Group:		System/Internationalization
Requires:	%{libintl} = %{EVRD}

%description base
This package contains the basic binary from %{name}. It is splitted from
%{name} because initscript need it to show translated boot messages.

%if %{with java}
%package java
Summary:	Java binding for GNU gettext
Group:		System/Internationalization
Requires:	%{name} = %{version}

%description java
This package contains class file that implements the main GNU libintl
functions in Java. This allows compiling GNU gettext message catalogs
into Java ResourceBundle classes.
%endif

%if %{with csharp}
%package csharp
Summary:	C# binding for GNU gettext
Group:		System/Internationalization
Requires:	mono

%description csharp
This package contains class file that implements the main GNU libintl
functions in C#. This allows compiling GNU gettext message catalogs
into C# dll or resource files.
%endif

%package emacs
Summary:	Emacs editor integration for gettext
Enhances:	emacs
Requires:	emacs

%description emacs
Emacs editor integration for gettext

%prep
%autosetup -p1

# Defeat libtextstyle attempt to bundle libxml2.  The comments
# indicate this is done because the libtextstyle authors do not want
# applications using their code to suffer startup delays due to the
# relocations in the two libraries.  This is not a sufficient reason for us.
#rm -rf libtextstyle/lib/{glib,libxml}
#for l in LIBGLIB LIBXML; do
#    sed -i -e "s,\(gl_$l(\[\).*\(\])\),\1no\2,g" $(grep -rl -e "gl_$l(\[.*\])")
#done
sed -e 's/\(gl_cv_libxml_force_included=\)yes/\1no/' \
    -i libtextstyle/configure

export LIBTOOL=slibtool
slibtoolize
./autogen.sh --skip-gnulib

export CONFIGURE_TOP=$(pwd)

%if %with java
. %{_sysconfdir}/profile.d/90java.sh
%endif

%if %{with compat32}
mkdir build32
cd build32
# Native cc is clang, and the 32-bit configure macro does not force gcc.
# Clang mishandles -m32, so this build must use gcc.
export CC=gcc
export CXX=g++
CC=gcc CXX=g++ \
%configure32 --without-emacs --without-included-glib --without-included-libxml
unset CC
unset CXX
cd ..
%endif

mkdir build
cd build
# ARM -fuse-ld=bfd addition is a workaround for a crash in
# ARM32 ld.gold when linking clang++ code.
# FIXME remove when binutils is fixed.
%ifarch %{arm}
CXXFLAGS="%{optflags} -fuse-ld=bfd" \
%endif
%configure \
	--disable-static \
	--disable-rpath \
	--enable-shared \
	--with-included-libintl \
	--without-included-regex \
	--without-included-glib \
	--with-included-libcroco \
	--enable-openmp \
	--without-emacs \
%if %{with csharp}
	--enable-csharp=mono \
%else
	--disable-csharp \
%endif
%if ! %{with java}
	--disable-java \
%endif

%build
%if %with java
. %{_sysconfdir}/profile.d/90java.sh
%endif

# gettext has become a bit of a mess, with multiple copies of gnulib
# that end up putting -I on each other, resulting in
# #include_next <stdlib.h> including yet another copy of gnulib's
# version when it is meant to include the system header
#find . -name stdlib.in.h |xargs sed -i -e 's,@INCLUDE_NEXT@ @NEXT_STDLIB_H@,include "/usr/include/stdlib.h",'

%if %{with compat32}
CC=gcc CXX=g++ \
%make_build -C build32 LIBTOOL=slibtool
%endif

%make_build -C build LIBTOOL=slibtool

%if %{with check}
%check
LC_ALL=C make check
%endif

%install
%if %{with compat32}
%make_install -C build32 LIBTOOL=slibtool
# We get 64-bit versions of the same tools in
# %{_libdir}/gettext -- no need for duplication
rm -rf %{buildroot}%{_prefix}/lib/gettext
rm -rf %{buildroot}%{_prefix}/lib/GNU.Gettext.dll
%endif
%make_install -C build LIBTOOL=slibtool

# gettext 1.0 installs AM_ICONV and the other autoconf macros under
# %{_datadir}/gettext/m4. aclocal only searches %{_datadir}/aclocal.
mkdir -p %{buildroot}%{_datadir}/aclocal
for m in %{buildroot}%{_datadir}/gettext/m4/*.m4; do
	ln -sfn ../gettext/m4/${m##*/} %{buildroot}%{_datadir}/aclocal/${m##*/}
done

# remove unwanted files
rm -f %{buildroot}%{_includedir}/libintl.h \
      %{buildroot}%{_datadir}/locale/locale.alias
rm -f gettext-runtime/intl-java/javadoc2/package-list
rm -rf %{buildroot}%{_libdir}/*.a %{buildroot}%{_prefix}/lib/*.a

%if %{with emacs}
install -D -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/emacs/site-start.d/%{name}.el
install -d %{buildroot}%{_datadir}/emacs/site-lisp
install -m 644 gettext-tools/emacs/po-mode.el \
	gettext-tools/emacs/po-compat.el \
	gettext-tools/emacs/start-po.el \
	%{buildroot}%{_datadir}/emacs/site-lisp/
%endif

# remove non-standard lc directories
for i in en@boldquot en@quot ; do rm -rf %{buildroot}/%{_datadir}/locale/$i; done

# move installed doc back to %%doc
rm -rf htmldoc examples
mkdir htmldoc
for i in gettext-runtime/man/*.html; do
  rm -f %{buildroot}%{_datadir}/doc/gettext/`basename $i`
done
rm -rf %{buildroot}%{_datadir}/doc/gettext/javadoc*
mv %{buildroot}%{_datadir}/doc/gettext/* %{buildroot}/%{_datadir}/doc/libasprintf/* htmldoc ||:
mv htmldoc/examples examples

# remove java stuff, otherwise rpm complains
%if !%{with java}
rm -f %{buildroot}%{_libdir}/%{name}/gnu.gettext.* \
      %{buildroot}%{_datadir}/%{name}/*.jar
%endif

# cleanup rpaths
for i in %{buildroot}%{_bindir}/* $(find %{buildroot}%{_libdir} -type f); do
    if file $i | grep "ELF 64-bit" >/dev/null; then
	chrpath -l $i && chrpath --delete $i
    fi
done

%find_lang %{name} --all-name

# libintl is completely superflous (glibc, musl and uClibc-ng all have
# its functionality built in), so let's avoid bloat where possible...
# (We need libintl.so.8 anyway, for 3rd party applications built on
# other distros)
rm -f %{buildroot}%{_libdir}/libintl.so
cat >%{buildroot}%{_libdir}/libintl.so <<EOF
/* GNU ld script */
EOF

%if %{with compat32}
rm -f %{buildroot}%{_prefix}/lib/libintl.so
cat >%{buildroot}%{_prefix}/lib/libintl.so <<EOF
/* GNU ld script */
EOF
%endif

# For some reason, the post scripts fail to do this
#strip --strip-unneeded %buildroot/%_lib/libintl.so.8.*
%define strip_boot %{_target_platform}-strip
%{strip_boot} --strip-unneeded %{buildroot}%{_libdir}/libintl.so.*

%files
%doc AUTHORS README COPYING gettext-runtime/ABOUT-NLS gettext-runtime/BUGS NEWS THANKS
%{_bindir}/envsubst
%{_bindir}/gettext.sh
%{_bindir}/msg*
%{_bindir}/recode-sr-latin
%{_bindir}/xgettext
%{_bindir}/po-fetch
%{_bindir}/spit
%dir %{_datadir}/gettext
%{_datadir}/gettext/disclaim-translations.txt
%{_datadir}/gettext/schema
%{_datadir}/%{name}/msgunfmt.tcl
%{_datadir}/%{name}/projects
%{_datadir}/%{name}/javaversion.class
%{_datadir}/%{name}/styles
%dir %{_datadir}/%{name}-%{version}
%{_datadir}/%{name}-%{version}/its
%dir %{_libexecdir}/%{name}
%{_libexecdir}/%{name}/cldr-plurals
%{_libexecdir}/%{name}/hostname
%{_libexecdir}/%{name}/project-id
%{_libexecdir}/%{name}/urlget
%{_libexecdir}/%{name}/user-email
%if %{with java}
%exclude %{_libdir}/%{name}/gnu.gettext.*
%endif
%doc %{_infodir}/gettext.*
%doc %{_mandir}/man1/envsubst.*
%doc %{_mandir}/man1/msg*
%doc %{_mandir}/man1/xgettext.*
%doc %{_mandir}/man1/recode-sr-latin.*
%doc %{_mandir}/man1/po-fetch.*
%doc %{_mandir}/man1/spit.*

%files base -f %{name}.lang
%doc gettext-runtime/man/*.1.html
%doc gettext-runtime/intl/COPYING*
%{_bindir}/gettext
%{_bindir}/ngettext
%{_bindir}/printf_gettext
%{_bindir}/printf_ngettext
%doc %{_mandir}/man1/gettext*
%doc %{_mandir}/man1/ngettext*
%doc %{_mandir}/man1/printf_gettext.*
%doc %{_mandir}/man1/printf_ngettext.*

%if %{with emacs}
%files emacs
%config(noreplace) %{_sysconfdir}/emacs/site-start.d/*.el
%{_datadir}/emacs/site-lisp/*.el*
%endif

%files -n %{libintl}
%{_libdir}/libintl.so.%{intl_major}*

%files -n %{libasprintf}
%{_libdir}/libasprintf.so.%{major}*

%files -n %{libgettextpo}
%{_libdir}/libgettextpo.so.%{extpo_major}*

%files -n %{libgettextmisc}
%{_libdir}/libgettextlib-*.so
%{_libdir}/libgettextsrc-*.so

%files -n %{devname}
%doc gettext-runtime/man/*.3.html examples htmldoc
%{_bindir}/autopoint
%{_bindir}/gettextize
%{_datadir}/%{name}/ABOUT-NLS
%{_datadir}/%{name}/archive*
%{_datadir}/%{name}/config.rpath
%{_datadir}/%{name}/*.h
%{_datadir}/%{name}/po
%{_datadir}/%{name}/m4
%{_datadir}/aclocal/*
%{_includedir}/*
%exclude %{_includedir}/textstyle.h
%doc %{_infodir}/autosprintf*
# "lib*.so" cannot be used (it should be 'lib[^\.]*\.so' regexp in fact
# but using regexp is not possible here; so we list all files manually
%{_libdir}/libasprintf.so
%{_libdir}/libgettextlib.so
%{_libdir}/libgettextpo.so
%{_libdir}/libgettextsrc.so
%{_libdir}/libintl.so
%doc %{_mandir}/man1/autopoint.*
%doc %{_mandir}/man3/*

%if %{with java}
%files java
%doc gettext-runtime/intl-java/javadoc*
%{_libdir}/%{name}/gnu.gettext.*
%{_datadir}/%{name}/*.jar
%endif

%if %{with csharp}
%files csharp
%doc gettext-runtime/intl-csharp/csharpdoc/*
%{_libdir}/*.dll
%{_libdir}/gettext/*.exe
%endif

%if %{with compat32}
%files -n %{lib32intl}
%{_prefix}/lib/preloadable_libintl.so

%files -n %{lib32asprintf}
%{_prefix}/lib/libasprintf.so.%{major}*

%files -n %{lib32gettextpo}
%{_prefix}/lib/libgettextpo.so.%{extpo_major}*

%files -n %{lib32gettextmisc}
%{_prefix}/lib/libgettextlib-*.so
%{_prefix}/lib/libgettextsrc-*.so

%files -n %{dev32name}
%{_prefix}/lib/libasprintf.so
%{_prefix}/lib/libgettextlib.so
%{_prefix}/lib/libgettextpo.so
%{_prefix}/lib/libgettextsrc.so
%{_prefix}/lib/libintl.so
%endif

%package -n %{libtextstyle}
Summary: TextStyle library
Group: System/Libraries

%description -n %{libtextstyle}
GNU libtextstyle provides an easy way to add styling to programs that produce
output to a console or terminal emulator window. It does this in a way that
allows the end user to customize the styling using the industry standard,
namely Cascading Style Sheets (CSS).

%package -n %{devtextstyle}
Summary: TextStyle library
Group: Development/Libraries
Requires: %{libtextstyle} = %{EVRD}

%description -n %{devtextstyle}
GNU libtextstyle provides an easy way to add styling to programs that produce
output to a console or terminal emulator window. It does this in a way that
allows the end user to customize the styling using the industry standard,
namely Cascading Style Sheets (CSS).

%files -n %{libtextstyle}
%{_libdir}/libtextstyle.so.0*

%files -n %{devtextstyle}
%{_libdir}/libtextstyle.so
%{_infodir}/libtextstyle.info*
%{_includedir}/textstyle.h
%doc %{_docdir}/libtextstyle

%if %{with compat32}
%package -n %{lib32textstyle}
Summary: TextStyle library
Group: System/Libraries

%description -n %{lib32textstyle}
GNU libtextstyle provides an easy way to add styling to programs that produce
output to a console or terminal emulator window. It does this in a way that
allows the end user to customize the styling using the industry standard,
namely Cascading Style Sheets (CSS).

%package -n %{dev32textstyle}
Summary: TextStyle library
Group: Development/Libraries
Requires: %{lib32textstyle} = %{EVRD}
Requires: %{devtextstyle} = %{EVRD}

%description -n %{dev32textstyle}
GNU libtextstyle provides an easy way to add styling to programs that produce
output to a console or terminal emulator window. It does this in a way that
allows the end user to customize the styling using the industry standard,
namely Cascading Style Sheets (CSS).

%files -n %{lib32textstyle}
%{_prefix}/lib/libtextstyle.so.0*

%files -n %{dev32textstyle}
%{_prefix}/lib/libtextstyle.so
%endif
