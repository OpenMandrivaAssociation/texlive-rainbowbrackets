%global tl_name rainbowbrackets
%global tl_revision 75976

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.3.2
Release:	%{tl_revision}.1
Summary:	Automatic coloring of nested parentheses
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/rainbowbrackets
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/rainbowbrackets.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/rainbowbrackets.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
The primary function of this package is to replicate a common feature
found in many integrated development environments (IDEs), wherein
matching parentheses at the same nesting level are assigned
corresponding colors. This visual aid facilitates improved readability
and cognitive parsing of complex expressions.

