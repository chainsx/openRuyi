# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-script-realm-iframe
Version:        0.3.0-rc.5
Release:        %autorelease
Summary:        Optional iframe ScriptRealm provider
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:c8df583f5a0e35022d390cb95a2bca675a932884a0f9aa8ae80ebe495dae13fc
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-script-realm-iframe/-/dsh-client-script-realm-iframe-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-script-realm-iframe) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Optional iframe ScriptRealm provider

%prep
%setup -q -n package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a . %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-script-realm-iframe

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-script-realm-iframe/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-script-realm-iframe

%changelog
%autochangelog
