# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           pi
Version:        1.11.0
Release:        %autorelease
Summary:        Earendil Works Pi terminal coding agent
License:        MIT AND Apache-2.0 AND BSD-3-Clause AND ISC AND 0BSD AND BlueOak-1.0.0 AND Unlicense
URL:            https://github.com/earendil-works/pi
VCS:            git:https://github.com/earendil-works/pi.git
#!RemoteAsset:  sha256:a8d6a684af4c6744dafc12a72a58e85aa188534f54dee4db03a277e3a9e2638e
Source0:        https://registry.npmjs.org/@earendil-works/pi-coding-agent/-/pi-coding-agent-%{version}.tgz
#!RemoteAsset:  sha256:e2bfb42c6d022aff50477205bebca4b66b85e30afdf434ae937c555a469d8a2e
Source1:        https://github.com/chainsx/openRuyi/raw/pi-vendor/pi-node-modules-%{version}.tar.zst
Source2:        LICENSE
BuildArch:      noarch

Patch2000:      2000-use-modular-runtime.patch
Patch2001:      2001-disable-self-update.patch

BuildRequires:  nodejs >= 22.19
BuildRequires:  tar
BuildRequires:  zstd
Requires:       nodejs >= 22.19
Recommends:     fd
Recommends:     ripgrep

%description
Pi is a terminal coding agent with read, bash, edit, and write tools. It
supports interactive, print, JSON, and RPC modes and includes a pinned
Node.js dependency tree.

%prep
%setup -q -n package
%patch -P2000 -p1
%patch -P2001 -p1
cp %{SOURCE2} LICENSE
tar --use-compress-program=zstd -xf %{SOURCE1}

# The modular entry points replace the duplicate bundled runtime.
rm -rf dist/bundle

# Examples are development fixtures and are not needed at runtime.
rm -rf examples

# The upstream package ships x86_64 and aarch64 native addons only. Pi falls
# back to command-line clipboard tools on other architectures.
find node_modules/@earendil-works/pi-tui/native -type f -name '*.node' -delete

# The optional image-conversion addon is a prebuilt WebAssembly blob without
# corresponding source in the npm artifact.
rm -rf node_modules/@silvia-odwyer/photon-node

find . -type f \( -name '*.map' -o -name '*.d.ts' \) -delete

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@earendil-works
cp -a . %{buildroot}%{_prefix}/lib/node_modules/@earendil-works/pi-coding-agent
install -d -m 0755 %{buildroot}%{_bindir}
ln -s ../lib/node_modules/@earendil-works/pi-coding-agent/dist/cli.js \
    %{buildroot}%{_bindir}/pi

%check
%{buildroot}%{_bindir}/pi --version

%files
%license LICENSE
%doc README.md CHANGELOG.md
%dir %{_prefix}/lib/node_modules/@earendil-works
%{_prefix}/lib/node_modules/@earendil-works/pi-coding-agent
%{_bindir}/pi

%changelog
%autochangelog
