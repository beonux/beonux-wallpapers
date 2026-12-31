<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

<p align="center">
  <img src="https://cloudcdn.pro/beonux-icons/v1/logos/beonux-icons.svg" alt="Beonux b logo" width="128" />
</p>

<h1 align="center">beonux-wallpapers</h1>

<p align="center">
  Six wallpapers for Beonux, each with a dark and a light side, at 6016 by 3384 pixels.
</p>

<p align="center">
  <a href="https://github.com/beonux/beonux-wallpapers/actions"><img src="https://img.shields.io/github/actions/workflow/status/beonux/beonux-wallpapers/ci.yml?event=pull_request&amp;style=for-the-badge&amp;logo=github" alt="Build" height="28" /></a>
  <a href="https://github.com/beonux/beonux-wallpapers"><img src="https://img.shields.io/badge/source-v0.0.1-fc8d62?style=for-the-badge&amp;logo=github" alt="Source v0.0.1" height="28" /></a>
  <a href="DEVELOPMENT.md"><img src="https://img.shields.io/badge/docs-guide-393D8F?style=for-the-badge&amp;labelColor=555555&amp;logo=readthedocs" alt="Docs" height="28" /></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/beonux/beonux-wallpapers"><img src="https://img.shields.io/ossf-scorecard/github.com/beonux/beonux-wallpapers?style=for-the-badge&amp;label=OpenSSF%20Scorecard&amp;logo=openssf" alt="OpenSSF Scorecard" height="28" /></a>
  <a href="https://www.bestpractices.dev/projects/19078"><img src="https://img.shields.io/cii/percentage/19078?style=for-the-badge&amp;label=OpenSSF%20Best%20Practices&amp;logo=openssf" alt="OpenSSF Best Practices" height="28" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/pictures-CC0%201.0-blue.svg?style=for-the-badge" alt="Pictures: CC0 1.0" height="28" /></a>
  <a href="#requirements"><img src="https://img.shields.io/badge/JPEG%20%7C%20PNG-93450a.svg?style=for-the-badge" alt="JPEG and PNG files" height="28" /></a>
</p>

<p align="center">
  <img src="https://cloudcdn.pro/beonux-wallpapers/v1/images/overview-six-0.0.1.jpg" alt="The six wallpapers, dark on the left and light on the right: the inside of a hot-air balloon, snowy peaks at dawn, a peacock, falling golden light, a man and a dog in a canoe, and a jetty at sunrise." width="100%" />
</p>

---

## Contents

**Getting started**

- [Install](#install)
- [Requirements](#requirements)
- [Quick Start](#quick-start)

**The beonux-wallpapers ecosystem**

- [The beonux-wallpapers ecosystem](#the-beonux-wallpapers-ecosystem)

**Wallpaper reference**

- [Capabilities at a glance](#capabilities-at-a-glance)
- [Ecosystem comparison](#ecosystem-comparison)
- [Benchmarks](#benchmarks)
- [Features](#features)
- [Configuration](#configuration)
- [Examples](#examples)

**Operational**

- [When not to use beonux-wallpapers](#when-not-to-use-beonux-wallpapers)
- [Development](#development)
- [Security](#security)
- [Documentation](#documentation)
- [Stability guarantees](#stability-guarantees)
- [License](#license)

---

## Install

Copy the twelve JPEG files into `/usr/share/beonux/wallpapers`:

```sh
git clone https://github.com/beonux/beonux-wallpapers.git
cd beonux-wallpapers
sudo make install
```

On Arch Linux and its relatives, `makepkg -si` builds the same files as a package.

---

## Requirements

Any program that opens JPEG files. The twelve files take about 33.0 MB once installed. The clone also holds the PNG masters, about 192.1 MB. An open picture needs about 81 MB of memory, before a desktop makes it smaller for the screen.

---

## Quick Start

```sh
make test
open wallpapers/balloon-dark.png
```

`make test` compares each picture with the approved one. On Linux, use `xdg-open` instead of `open`.

---

## The beonux-wallpapers ecosystem

Start with the [Beonux website](https://beonux.com/) for a tour of the desktop, or read the [USB guide](https://github.com/beonux/beonux-core/blob/main/docs/LIVE-ISO.md) to try it on your computer.

| Component | Purpose | Use case |
| :--- | :--- | :--- |
| [beonux.github.io](https://github.com/beonux/beonux.github.io) | The website, beonux.com. | Discover |
| [beonux-wiki](https://github.com/beonux/beonux-wiki) | The handbook, from the first start to troubleshooting. | Discover |
| [beonux-typography](https://github.com/beonux/beonux-typography) | How Beonux uses type, as a website in English and French. | Discover |
| [beonux-core](https://github.com/beonux/beonux-core) | The system image, its installer and its image tests. | Install |
| [beonux-mac](https://github.com/beonux/beonux-mac) | A Mac app that puts Beonux beside macOS. In preparation. | Install |
| [beonux-iso](https://github.com/beonux/beonux-iso) | The earlier builder of a live USB key. Archived: beonux-core does this now. | Install |
| [beonux-calamares](https://github.com/beonux/beonux-calamares) | The earlier graphical installer. Archived: beonux-core does this now. | Install |
| [beonux-shell](https://github.com/beonux/beonux-shell) | The top bar, dock, launcher, control centre and lock screen. | Desktop |
| [beonux-makiniri](https://github.com/beonux/beonux-makiniri) | The window manager of Beonux, and a Mac app with the same layout. | Desktop |
| [beonux-settings](https://github.com/beonux/beonux-settings) | System Settings, one app for every setting. | Desktop |
| [beonux-ai](https://github.com/beonux/beonux-ai) | The offline assistant, off until you turn it on. | Desktop |
| [beonux-fonts](https://github.com/beonux/beonux-fonts) | Beonux Sans, its terminal cut, and fonts for other languages. | Desktop |
| [beonux-icons](https://github.com/beonux/beonux-icons) | The icons, for light and dark. | Desktop |
| [beonux-wallpapers](https://github.com/beonux/beonux-wallpapers) | The wallpapers, each for light and dark. | Desktop |
| [beonux-plymouth](https://github.com/beonux/beonux-plymouth) | The picture while the computer starts. | Desktop |
| [beonux-common](https://github.com/beonux/beonux-common) | The code that the Beonux apps share. In preparation. | Apps |
| [beonux-preview](https://github.com/beonux/beonux-preview) | Pictures and PDF files. In preparation. | Apps |
| [beonux-video](https://github.com/beonux/beonux-video) | Video Player. In preparation. | Apps |
| [beonux-music](https://github.com/beonux/beonux-music) | Audio Player. In preparation. | Apps |
| [beonux-terminal](https://github.com/beonux/beonux-terminal) | Terminal, for people who type commands. In preparation. | Apps |
| [beonux-calculator](https://github.com/beonux/beonux-calculator) | Calculator, with exact fractions, units and a list of sums. In preparation. | Apps |
| [beonux-calendar](https://github.com/beonux/beonux-calendar) | Calendar, kept in one file on the computer. In preparation. | Apps |
| [beonux-clock](https://github.com/beonux/beonux-clock) | Clock: world times, alarms, a stopwatch and timers. In preparation. | Apps |
| [beonux-qr](https://github.com/beonux/beonux-qr) | QR codes, as a Rust library. | System |
| [beonux-passkey](https://github.com/beonux/beonux-passkey) | Passkeys kept on the computer. In preparation. | System |
| [beonux-inventory](https://github.com/beonux/beonux-inventory) | Search everything that Beonux is made of. | System |
| [beonux-decisions](https://github.com/beonux/beonux-decisions) | The rules for updates and for going back, with their proofs. | System |
| [beonux-upgrade](https://github.com/beonux/beonux-upgrade) | Updates: look for one, try it, keep it or go back. | Maintenance |
| [beonux-recovery](https://github.com/beonux/beonux-recovery) | Tools that repair a computer that does not start. | Maintenance |
| [beonux-press](https://github.com/beonux/beonux-press) | Pictures, artwork and facts for reviewers. | Project |
| [beonux-i18n](https://github.com/beonux/beonux-i18n) | The words of every translation, their style rules and one check. | Project |
| [.github](https://github.com/beonux/.github) | The page of the organisation and the rules of the community. | Project |

---

## Capabilities at a glance

| Area | Capability | Status |
| :--- | :--- | :--- |
| Balloon | Looking up into a hot-air balloon, blue and violet | Included, dark and light |
| Peak | Snowy mountains as the sun comes up | Included, dark and light |
| Peacock | A peacock in front of its open tail, blue and green | Included, dark and light |
| Golden light | Lines of gold that fall from the top | Included, dark and light |
| Boat | A man and a black dog in a canoe, on a misty lake | Included, dark and light |
| Jetty | A wooden jetty and a small boat as the sun comes up | Included, dark and light |

---

## Ecosystem comparison

| Project | Holds | Use it for |
| :--- | :--- | :--- |
| **beonux-wallpapers** | Finished pictures and their sources | A picture behind your windows |
| [beonux-core](https://github.com/beonux/beonux-core) | The first Beonux wallpapers, drawn by a program | The system as it ships |

See [the comparison](docs/COMPARISON.md).

---

## Benchmarks

Nothing here runs on your computer, so there is no speed to measure. What counts is the size of the files.

| Scenario | Result | Environment |
| :--- | ---: | :--- |
| Twelve installed files | 33.0 MB | JPEG, quality 93, full colour detail |
| Twelve masters | 192.1 MB | PNG, 8 bits for each colour |
| Smallest and largest file | 1.3 MB and 4.0 MB | Dark peak and light balloon, JPEG |

See [the sizes](docs/BENCHMARKS.md).

---

## Features

- **Made as pairs.** Both sides are the same picture with the same crop. Only the light changes.
- **Large.** 6016 by 3384 pixels is wider than a 5K screen.
- **Free photos.** Every photo was published under Creative Commons Zero. The [credits](CREDITS.md) name the photographers and the evidence.
- **Easy to check.** Each file has a fingerprint: [the copies](jpeg/SHA256SUMS), [the masters](wallpapers/SHA256SUMS).

---

## Configuration

The installed files are called `<name>-dark.jpg` and `<name>-light.jpg`. The PNG masters stay in `wallpapers/`. `PREFIX` and `DESTDIR` change where `make install` puts them.

---

## Examples

Install for yourself only, without `sudo`:

```sh
make install PREFIX="$HOME/.local"
```

Check the files you downloaded:

```sh
cd jpeg && shasum -a 256 -c SHA256SUMS
```

---

## When not to use beonux-wallpapers

- Your screen is wider than 6016 pixels: the picture has to be enlarged.
- You need every part sharp up close. Boat comes from a photo 5,437 pixels wide, so it is slightly enlarged. In peacock, only the head and the near feathers are in focus.
- You put dark text straight on the picture. Light balloon and light peak have deep dark areas.

---

## Development

```sh
make test
```

It checks the pictures, their sources and these pages, and fails unless the tests run every line of our Python. See [DEVELOPMENT.md](DEVELOPMENT.md).

---

## Security

The repository holds pictures and a few checks. Nothing in it runs after you install it, and nothing connects to the internet. Report a problem in private, as [SECURITY.md](SECURITY.md) says.

---

## Documentation

- [How to choose, install and remove them](docs/USER-MANUAL.md)
- [The photographers and their photos](CREDITS.md)
- [The full record of each picture](data/wallpapers.toml)
- [How the pieces fit](docs/ARCHITECTURE.md)
- [How to work on it](DEVELOPMENT.md)
- [What a release has](docs/PACKAGING.md)
- [What could go wrong](docs/THREAT_MODEL.md)
- [When something needs doing](docs/RUNBOOK.md)
- [Handbook](https://docs.beonux.com/)
- [What comes from other people](docs/DEPENDENCIES.md)
- [Check who signed it](docs/VERIFYING.md)
- [Decisions](docs/adr/README.md)

---

## Stability guarantees

A published file never changes under the same name and version. Names and the folder stay the same through every `0.0.x` version. A changed picture comes with a new version and a new fingerprint.

---

## License

The code is under MIT or Apache-2.0, at your option. The pictures are under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/): copy, change or sell them, without asking and without naming us. We name the photographers in the [credits](CREDITS.md). See [LICENSE](LICENSE).
