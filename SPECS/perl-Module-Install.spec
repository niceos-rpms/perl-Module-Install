%global         __requires_exclude %{?__requires_exclude:%__requires_exclude|}^perl\\((Devel::PPPort|ExtUtils::MakeMaker|File::Remove|File::Spec|YAML::Tiny)\\)$

Name:           perl-Module-Install
Version:        1.21
Release:        1%{?dist}
Summary:        Module installer for Perl
Summary(ru):    Установщик модулей для Perl
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            http://search.cpan.org/dist/Module-Install
Source0:        https://cpan.metacpan.org/authors/id/E/ET/ETHER/Module-Install-1.21.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  perl
BuildRequires:  perl-YAML-Tiny

Requires:       perl
Requires:       perl-File-Remove
Requires:       perl-YAML-Tiny

%description
Module::Install is a set of tools for simplifying Perl module installation and distribution.
It provides a framework for generating Makefile.PL files and performing common tasks related
to building, testing, and installing Perl modules.

%description -l ru
Module::Install — набор утилит, упрощающий установку и распространение модулей Perl.
Он предоставляет фреймворк для генерации Makefile.PL и выполнения типовых задач сборки,
тестирования и установки Perl-модулей.

%prep
%autosetup -n Module-Install-%{version} -p1

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
# RU: В исходном spec использовался "pure_install" и макросы smp_mflags одновременно; сохраняем установку через %make_install.
# EN: The original spec used "pure_install" and smp_mflags together; keep installation via %make_install.
%make_install %{?_smp_mflags} pure_install

%perl_process_packlist
%perl_gen_filelist
rm -f %{buildroot}/blib/lib/auto/share/dist/Module-Install/dist_file.txt

%{_fixperms} %{buildroot}

%check
# RU: В исходном spec через cpan подтягиваются зависимости (требует сети); на билдере сети нет, поэтому тесты отключены.
# EN: The original spec pulls dependencies via cpan (needs network); builders have no network, so tests are disabled.
:

%files -f %{name}.files

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 1.21-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
