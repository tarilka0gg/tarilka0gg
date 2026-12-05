<div align="center">

<img src="assets/terminal.svg?v=3" alt="tarilka0gg@gentoo: whoami, echo $DISTRO, cat ~/.stack, ls ~/projects" width="760">

<br>

<a href="https://github.com/tarilka0gg?tab=followers"><img alt="followers" src="https://img.shields.io/github/followers/tarilka0gg?style=for-the-badge&logo=github&color=D1BEA1&labelColor=271b10"></a>
<a href="https://github.com/tarilka0gg/simple-linux/releases/latest"><img alt="latest release" src="https://img.shields.io/github/v/release/tarilka0gg/simple-linux?style=for-the-badge&label=Simple%20Linux&color=D1BEA1&labelColor=271b10"></a>
<a href="https://github.com/tarilka0gg?tab=repositories"><img alt="repositories" src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fapi.github.com%2Fusers%2Ftarilka0gg&query=%24.public_repos&style=for-the-badge&label=repositories&color=D1BEA1&labelColor=271b10"></a>
<a href="https://tarilka0gg.github.io"><img alt="website" src="https://img.shields.io/badge/site-tarilka0gg.github.io-D1BEA1?style=for-the-badge&logo=githubpages&logoColor=EAD6B5&labelColor=271b10"></a>

</div>

## About

I write **Simple Linux**, a small distribution on top of Gentoo, and the Linux tools around it, mostly in **Rust**: an installer, an app
installer, an app store for Portage, terminal helpers, a screen streamer. I also keep notes and write docs about how it all works.

- Gentoo and OpenRC on a laptop I tune myself (kernel, power, GPU), so the tools come from things I actually needed.
- Programs in the same family look alike: GTK4 and libadwaita, one language setting, English by default.
- Every project has screenshots and a README that says what was tested and what was not.
- I work with [**BreezyOps Development Labs**](https://github.com/breezyops-devlabs), where I am a co-founder of several projects and a founding engineer, working with Daniel Robbins, the creator of Gentoo and Funtoo. More below in [Upstream work](#upstream-work).

## What I am building

<table>
  <tr>
    <td width="50%"><a href="https://github.com/tarilka0gg/simple-linux"><img src="https://raw.githubusercontent.com/tarilka0gg/simple-linux/main/docs/img/0.2.33/live-desktop.png" alt="Simple Linux" width="100%"></a></td>
    <td width="50%"><a href="https://github.com/tarilka0gg/gentoo-installer"><img src="https://raw.githubusercontent.com/tarilka0gg/simple-linux/main/docs/img/0.2.33/07-software-expanded.png" alt="Installer" width="100%"></a></td>
  </tr>
  <tr>
    <td valign="top"><b><a href="https://github.com/tarilka0gg/simple-linux">Simple Linux</a></b><br><sub>A small Gentoo-based live system with its own installer: online and offline ISOs, a kernel matched to your hardware, niri and Noctalia.</sub></td>
    <td valign="top"><b><a href="https://github.com/tarilka0gg/gentoo-installer">Installer</a></b><br><sub>Text and GTK4 frontends over one Rust core. Flavors, software groups, screenshots of every program, resume after a failure.</sub></td>
  </tr>
  <tr>
    <td width="50%"><a href="https://github.com/tarilka0gg/ustan"><img src="https://raw.githubusercontent.com/tarilka0gg/ustan/master/docs/img/manager.png" alt="ustan" width="100%"></a></td>
    <td width="50%"><a href="https://github.com/tarilka0gg/portage-store"><img src="https://raw.githubusercontent.com/tarilka0gg/portage-store/master/docs/screenshots/explore.png" alt="Portage Store" width="100%"></a></td>
  </tr>
  <tr>
    <td valign="top"><b><a href="https://github.com/tarilka0gg/ustan">ustan</a></b><br><sub>A Windows-style app installer for Linux: .deb, .rpm, AppImage, snap, Flatpak, .exe. No root, clean uninstall.</sub></td>
    <td valign="top"><b><a href="https://github.com/tarilka0gg/portage-store">Portage Store</a></b><br><sub>An app store for Gentoo Portage: browse, search, USE flags, updates, a CLI companion on the same core.</sub></td>
  </tr>
  <tr>
    <td width="50%"><a href="https://github.com/tarilka0gg/tui-shim"><img src="https://raw.githubusercontent.com/tarilka0gg/tui-shim/master/docs/img/picker.png" alt="tui-shim" width="100%"></a></td>
    <td width="50%"><a href="https://github.com/tarilka0gg/Ring-2Zero"><img src="https://raw.githubusercontent.com/tarilka0gg/Ring-2Zero/remaster/docs/img/stream.png" alt="Ring-2Zero" width="100%"></a></td>
  </tr>
  <tr>
    <td valign="top"><b><a href="https://github.com/tarilka0gg/tui-shim">tui-shim</a></b><br><sub>Terminal apps that behave like desktop apps: launchers, icons, palette theming and a file picker for editors.</sub></td>
    <td valign="top"><b><a href="https://github.com/tarilka0gg/Ring-2Zero">Ring-2Zero</a></b><br><sub>A Wayland screen streamer over WebRTC with tile-based diff encoding: your desktop in a browser tab.</sub></td>
  </tr>
</table>

## Stack

<div align="center">

<!-- stack:start -->
<img alt="C 74.5%" src="https://img.shields.io/badge/C-74.5%25-EAD6B5?style=for-the-badge&labelColor=271b10&logo=c&logoColor=EAD6B5"> <img alt="C++ 13.3%" src="https://img.shields.io/badge/C%2B%2B-13.3%25-D8C5A6?style=for-the-badge&labelColor=271b10&logo=cplusplus&logoColor=EAD6B5"> <img alt="Python 3.8%" src="https://img.shields.io/badge/Python-3.8%25-D1BEA1?style=for-the-badge&labelColor=271b10&logo=python&logoColor=EAD6B5"> <img alt="CUDA 3.5%" src="https://img.shields.io/badge/CUDA-3.5%25-C8B699?style=for-the-badge&labelColor=271b10&logo=nvidia&logoColor=EAD6B5"> <img alt="Rust 2.9%" src="https://img.shields.io/badge/Rust-2.9%25-B6A58A?style=for-the-badge&labelColor=271b10&logo=rust&logoColor=EAD6B5"> <img alt="Shell 1.1%" src="https://img.shields.io/badge/Shell-1.1%25-AD9C82?style=for-the-badge&labelColor=271b10&logo=gnubash&logoColor=EAD6B5"> <img alt="Zig 0.3%" src="https://img.shields.io/badge/Zig-0.3%25-9a8b74?style=for-the-badge&labelColor=271b10&logo=zig&logoColor=EAD6B5"> <img alt="ASM <0.1%" src="https://img.shields.io/badge/ASM-%3C0.1%25-75695f?style=for-the-badge&labelColor=271b10">
<!-- stack:end -->

<img alt="ROCm" src="https://img.shields.io/badge/ROCm-AD9C82?style=for-the-badge&logo=amd&logoColor=EAD6B5&labelColor=271b10"> <img alt="Linux" src="https://img.shields.io/badge/Linux-AD9C82?style=for-the-badge&logo=linux&logoColor=EAD6B5&labelColor=271b10"> <img alt="Gentoo" src="https://img.shields.io/badge/Gentoo-AD9C82?style=for-the-badge&logo=gentoo&logoColor=EAD6B5&labelColor=271b10"> <img alt="Wayland" src="https://img.shields.io/badge/Wayland-AD9C82?style=for-the-badge&logo=wayland&logoColor=EAD6B5&labelColor=271b10">

<sub>Language shares are bytes of code in my public and private repositories (forks excluded), same data as the card below.</sub>

</div>

## Numbers

<div align="center">

<img src="assets/stats.svg?v=2026-12-05" alt="public and private repositories, stars, followers and the languages I use" width="760">

</div>

## Upstream work

I am a co-founder of several projects at [BreezyOps Development Labs](https://github.com/breezyops-devlabs) and a founding engineer
there, together with [Daniel Robbins](https://github.com/danielrobbins) (creator of Gentoo and Funtoo). Most of that work is in the
company's private repositories, which are counted in the numbers above. In public, I send fixes to his open-source projects:

| Project | What I sent |
|---|---|
| [**unroot**](https://github.com/danielrobbins/unroot) | Fixes and cleanups for the Linux root filesystem tool: OCI layers, foreign-arch entry through QEMU, test builds without LTO. |
| [**keychain**](https://github.com/danielrobbins/keychain) | Fixes for the ssh-agent/gpg-agent manager: socket paths with `;`, csh history expansion. |
| [**sprouted-code**](https://github.com/danielrobbins/sprouted-code) | Making the documented local checks pass, executable helper scripts. |

## More repositories

| Repository | What it is | |
|---|---|---|
| [**simple-locale**](https://github.com/tarilka0gg/simple-locale) | One language setting for all my programs: a shared locale.toml, English by default. | ![stars](https://img.shields.io/github/stars/tarilka0gg/simple-locale?style=flat-square&color=AD9C82&labelColor=271b10&label=%E2%98%85) |
| [**simple-linux-binhost**](https://github.com/tarilka0gg/simple-linux-binhost) | Signed binary packages Gentoo's own binhost lacks: niri, Noctalia, ghostty. | ![stars](https://img.shields.io/github/stars/tarilka0gg/simple-linux-binhost?style=flat-square&color=AD9C82&labelColor=271b10&label=%E2%98%85) |
| [**simple-linux-configs**](https://github.com/tarilka0gg/simple-linux-configs) | Clean default configs for niri, Hyprland, Sway, Labwc, MangoWC, dwl and more, paired with Noctalia. | ![stars](https://img.shields.io/github/stars/tarilka0gg/simple-linux-configs?style=flat-square&color=AD9C82&labelColor=271b10&label=%E2%98%85) |
| [**kernel-matrix**](https://github.com/tarilka0gg/kernel-matrix) | A matrix of Linux kernel configs: CPU x GPU x platform x EC x modem, merged from Kconfig fragments. | ![stars](https://img.shields.io/github/stars/tarilka0gg/kernel-matrix?style=flat-square&color=AD9C82&labelColor=271b10&label=%E2%98%85) |
| [**telegram-helper-rs**](https://github.com/tarilka0gg/telegram-helper-rs) | A Rust rewrite of a Telegram helper: userbot, control bot, localhost dashboard, Zig SIMD helpers. | ![stars](https://img.shields.io/github/stars/tarilka0gg/telegram-helper-rs?style=flat-square&color=AD9C82&labelColor=271b10&label=%E2%98%85) |
| [**system-lab**](https://github.com/tarilka0gg/system-lab) | Laptop lab notes: BIOS unlock, undervolting, RAPL/EC turbo, Clang + AutoFDO kernel builds. | ![stars](https://img.shields.io/github/stars/tarilka0gg/system-lab?style=flat-square&color=AD9C82&labelColor=271b10&label=%E2%98%85) |
| [**power-scripts**](https://github.com/tarilka0gg/power-scripts) | Deep-idle power management scripts for a Victus 16 laptop (OpenRC, niri). | ![stars](https://img.shields.io/github/stars/tarilka0gg/power-scripts?style=flat-square&color=AD9C82&labelColor=271b10&label=%E2%98%85) |
| [**gpu-undervolt**](https://github.com/tarilka0gg/gpu-undervolt) | NVIDIA laptop GPU clock offset at boot through a throwaway headless Xorg. | ![stars](https://img.shields.io/github/stars/tarilka0gg/gpu-undervolt?style=flat-square&color=AD9C82&labelColor=271b10&label=%E2%98%85) |

## Say hi

Issues and ideas are welcome in any repository above. My personal site is
[tarilka0gg.github.io](https://tarilka0gg.github.io); releases and release notes live in
[Simple Linux releases](https://github.com/tarilka0gg/simple-linux/releases).

<sub>The terminal at the top is an animated SVG; the numbers card is rebuilt every day by <code>scripts/update_stats.py</code> in a GitHub Action.</sub>
