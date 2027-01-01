# MyChitChat 1.0.0.999 for MediaPortal 1.39

## Original project

- Original repository: https://github.com/nubuntu/mychitchat
- Original author(s): Anthrax
- Licence: GNU General Public License v2.0 (see nJim/gpl/COPYING.txt).
- This repository is an unofficial MediaPortal 1.39 port maintained by the
  Mediaportal-Plugin-Team. All credit for the original work remains with its authors.

Port of the MyChitChat XMPP/Jabber IM client (upstream GitHub `nubuntu/mychitchat`, author Anthrax) to MediaPortal 1.39 / .NET Framework 4.7.2.

## Status

| Item | Value |
|---|---|
| Version | 1.0.0.999 |
| Package | `MyChitChat-1.0.0.999.mpe1` (103 files) |
| Target | AnyCPU, .NET 4.7.2, MediaPortal 1.39 |
| Build | 0 errors (`MyChitChat.dll`, `nJim.dll`, bundled `agsXMPP.dll`) |
| Runtime | MediaPortal 1.39 x64 loads `MyChitChat.dll` 1.0.0.999 and starts the plugin |
| MPE1 probe | Preflight PASS; install 103 / remove 103 / 0 leftovers, 17 empty directories |
| Extension GUID | `c3b83028-a08b-464c-8e0f-119c72291b78` |

## Changes from upstream

- Both plugin and nJim projects retargeted to .NET Framework 4.7.2 / MSBuild 15; old post-build ILMerge/copy events removed; MP references point at 1.39.
- `CompatibleVersion` set to `1.39.0.0`, version raised to `1.0.0.999`; plugin now implements `IPlugin` (`Start`/`Stop` no-ops) and fixes the disabled plugin icon resource name.
- Package includes `MyChitChat.dll`, `nJim.dll`, `agsXMPP.dll`, German language file, original DefaultWide skin assets, and scaled Titan skin copies (1920x1080) for Main and Chat windows.
- Existing configuration from MP 1.1.7 may show decrypted-string errors until the Jabber account/password is re-entered in the plugin setup.
