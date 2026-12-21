<div align="center">

<img src="assets/terminal.svg?v=5" alt="tarilka0gg@gentoo: whoami, echo $DISTRO, cat ~/.stack, ls ~/projects" width="760">

<br>

<a href="https://github.com/tarilka0gg?tab=followers"><img alt="followers" src="https://img.shields.io/github/followers/tarilka0gg?style=for-the-badge&logo=github&color=1f6feb&labelColor=161b22"></a>
<a href="https://github.com/tarilka0gg/simple-linux/releases/latest"><img alt="latest release" src="https://img.shields.io/github/v/release/tarilka0gg/simple-linux?style=for-the-badge&label=Simple%20Linux&color=1f6feb&labelColor=161b22"></a>
<a href="https://github.com/tarilka0gg?tab=repositories"><img alt="repositories" src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fapi.github.com%2Fusers%2Ftarilka0gg&query=%24.public_repos&style=for-the-badge&label=repositories&color=1f6feb&labelColor=161b22"></a>
<a href="https://tarilka0gg.github.io"><img alt="website" src="https://img.shields.io/badge/site-tarilka0gg.github.io-1f6feb?style=for-the-badge&logo=githubpages&logoColor=white&labelColor=161b22"></a>

</div>

## About

I write **Simple Linux**, a small distribution on top of Gentoo, and the Linux tools around it, mostly in **Rust**: an installer, an app
installer, an app store for Portage, terminal helpers, a screen streamer. Lately also in **C**: my own terminal, **underterm**, and a family of
[terminal apps](#terminal-apps) that draw pictures and video in it: a YouTube player, a music player and a Telegram, WhatsApp and
Discord client. I also keep notes and write docs about how it all works.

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
    <td width="50%"><a href="https://github.com/tarilka0gg/ustan/tree/tui-shim"><img src="https://raw.githubusercontent.com/tarilka0gg/ustan/tui-shim/docs/img/picker.png" alt="tui-shim" width="100%"></a></td>
    <td width="50%"><a href="https://github.com/tarilka0gg/Ring-2Zero"><img src="https://raw.githubusercontent.com/tarilka0gg/Ring-2Zero/remaster/docs/img/stream.png" alt="Ring-2Zero" width="100%"></a></td>
  </tr>
  <tr>
    <td valign="top"><b><a href="https://github.com/tarilka0gg/ustan/tree/tui-shim">tui-shim</a></b><br><sub>Terminal apps that behave like desktop apps: launchers, icons, palette theming and a file picker for editors.</sub></td>
    <td valign="top"><b><a href="https://github.com/tarilka0gg/Ring-2Zero">Ring-2Zero</a></b><br><sub>A Wayland screen streamer over WebRTC with tile-based diff encoding: your desktop in a browser tab.</sub></td>
  </tr>
</table>

## Terminal apps

Programs that bring pictures, video, music and chat into the terminal, light enough to leave running. They share one idea:
crisp letters on top and a finer picture drawn **under** the text with kitty graphics. Each has a release archive for Linux x86_64
with what it needs inside.

<table>
  <tr>
    <td width="50%"><a href="https://github.com/tarilka0gg/underchat"><img src="https://raw.githubusercontent.com/tarilka0gg/underchat/master/assets/screens/tour.gif" alt="underchat" width="100%"></a></td>
    <td width="50%"><a href="https://github.com/tarilka0gg/ytcli"><img src="https://raw.githubusercontent.com/tarilka0gg/ytcli/master/assets/screens/player.png" alt="yt" width="100%"></a></td>
  </tr>
  <tr>
    <td valign="top"><b><a href="https://github.com/tarilka0gg/underchat">underchat</a></b> <code>chat</code><br><sub>Telegram, WhatsApp and Discord in one terminal window: pictures, stickers, GIFs, polls, reactions, and voice and video calls. Each network runs in its own helper process (C over TDLib, Go over whatsmeow, C for Discord).</sub></td>
    <td valign="top"><b><a href="https://github.com/tarilka0gg/ytcli">ytcli</a></b> <code>yt</code><br><sub>Your own YouTube feeds through your browser's login, with 60 fps video drawn in the terminal at about 3 % of one core. Sponsor segments skipped, updates itself.</sub></td>
  </tr>
  <tr>
    <td width="50%"><a href="https://github.com/tarilka0gg/mcli"><img src="https://raw.githubusercontent.com/tarilka0gg/mcli/main/assets/screens/now-playing.png" alt="mcli" width="100%"></a></td>
    <td width="50%"><a href="https://github.com/tarilka0gg/underlay"><img src="https://raw.githubusercontent.com/tarilka0gg/underlay/main/docs/over-mini.png" alt="underlay" width="100%"></a></td>
  </tr>
  <tr>
    <td valign="top"><b><a href="https://github.com/tarilka0gg/mcli">mcli</a></b> <code>music</code><br><sub>A music player for your own library and SoundCloud: spinning ASCII covers, synced lyrics, a 5-band equalizer, media keys. Every track you play is kept on disk.</sub></td>
    <td valign="top"><b><a href="https://github.com/tarilka0gg/underlay">underlay</a></b><br><sub>The Rust library under all of them, and a viewer: letters on top, Braille dots or tiny letters drawn under them, in 13 styles, from shared memory when it can.</sub></td>
  </tr>
  <tr>
    <td colspan="2" valign="top"><a href="https://github.com/tarilka0gg/underterm"><img src="https://raw.githubusercontent.com/tarilka0gg/underterm/master/data/underterm.svg" alt="underterm" width="56" align="left"></a><b><a href="https://github.com/tarilka0gg/underterm">underterm</a></b><br><sub>The terminal to run them in: written in C, drawn on the CPU for Wayland and X11, about 23 MB a window and on screen in 50 ms. Kitty graphics from shared memory, ligatures, colour emoji, kitty keyboard protocol, 100,000 lines of scrollback.</sub></td>
  </tr>
</table>

## Stack

<div align="center">

<!-- stack:start -->
<img alt="C 74.2%" src="https://img.shields.io/badge/C-74.2%25-555555?style=for-the-badge&logo=c&logoColor=white"> <img alt="C++ 13.1%" src="https://img.shields.io/badge/C%2B%2B-13.1%25-00599C?style=for-the-badge&logo=cplusplus&logoColor=white"> <img alt="Python 3.6%" src="https://img.shields.io/badge/Python-3.6%25-3572A5?style=for-the-badge&logo=python&logoColor=white"> <img alt="Rust 3.5%" src="https://img.shields.io/badge/Rust-3.5%25-dea584?style=for-the-badge&logo=rust&logoColor=black"> <img alt="CUDA 3.5%" src="https://img.shields.io/badge/CUDA-3.5%25-76b900?style=for-the-badge&logo=nvidia&logoColor=black"> <img alt="Shell 1.1%" src="https://img.shields.io/badge/Shell-1.1%25-89e051?style=for-the-badge&logo=gnubash&logoColor=black"> <img alt="Zig 0.3%" src="https://img.shields.io/badge/Zig-0.3%25-ec915c?style=for-the-badge&logo=zig&logoColor=black"> <img alt="ASM <0.1%" src="https://img.shields.io/badge/ASM-%3C0.1%25-6E4C13?style=for-the-badge&logoColor=white">
<!-- stack:end -->

<img alt="ROCm" src="https://img.shields.io/badge/ROCm-30363d?style=for-the-badge&logo=amd&logoColor=white&labelColor=161b22"> <img alt="Linux" src="https://img.shields.io/badge/Linux-30363d?style=for-the-badge&logo=linux&logoColor=white&labelColor=161b22"> <img alt="Gentoo" src="https://img.shields.io/badge/Gentoo-30363d?style=for-the-badge&logo=gentoo&logoColor=white&labelColor=161b22"> <img alt="Wayland" src="https://img.shields.io/badge/Wayland-30363d?style=for-the-badge&logo=wayland&logoColor=white&labelColor=161b22">

<sub>Language shares are bytes of code in my public and private repositories (forks excluded), same data as the card below.</sub>

</div>

## Numbers

<div align="center">

<img src="assets/stats.svg?v=2026-12-21" alt="public and private repositories, stars, followers and the languages I use" width="760">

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
| [**simple-locale**](https://github.com/tarilka0gg/simple-locale) | One language setting for all my programs: a shared locale.toml, English by default. | ![stars](https://img.shields.io/github/stars/tarilka0gg/simple-locale?style=flat-square&color=30363d&labelColor=161b22&label=%E2%98%85) |
| [**simple-linux-binhost**](https://github.com/tarilka0gg/simple-linux-binhost) | Signed binary packages Gentoo's own binhost lacks: niri, Noctalia, ghostty. | ![stars](https://img.shields.io/github/stars/tarilka0gg/simple-linux-binhost?style=flat-square&color=30363d&labelColor=161b22&label=%E2%98%85) |
| [**simple-linux-configs**](https://github.com/tarilka0gg/simple-linux-configs) | Clean default configs for niri, Hyprland, Sway, Labwc, MangoWC, dwl and more, paired with Noctalia. | ![stars](https://img.shields.io/github/stars/tarilka0gg/simple-linux-configs?style=flat-square&color=30363d&labelColor=161b22&label=%E2%98%85) |
| [**kernel-matrix**](https://github.com/tarilka0gg/kernel-matrix) | A matrix of Linux kernel configs: CPU x GPU x platform x EC x modem, merged from Kconfig fragments. | ![stars](https://img.shields.io/github/stars/tarilka0gg/kernel-matrix?style=flat-square&color=30363d&labelColor=161b22&label=%E2%98%85) |
| [**system-lab**](https://github.com/tarilka0gg/system-lab) | Laptop lab notes: BIOS unlock, undervolting, RAPL/EC turbo, Clang + AutoFDO kernel builds, plus the power-scripts and gpu-undervolt tools. | ![stars](https://img.shields.io/github/stars/tarilka0gg/system-lab?style=flat-square&color=30363d&labelColor=161b22&label=%E2%98%85) |

## Say hi

Issues and ideas are welcome in any repository above. My personal site is
[tarilka0gg.github.io](https://tarilka0gg.github.io); releases and release notes live in
[Simple Linux releases](https://github.com/tarilka0gg/simple-linux/releases).

<sub>The terminal at the top is an animated SVG; the numbers card is rebuilt every day by <code>scripts/update_stats.py</code> in a GitHub Action.</sub>
