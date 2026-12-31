<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# 4. One recipe, and an archive for the rest

Status: accepted
Written down: 2026-12-31

## Context

Wallpapers are pictures in a folder. Every system can show them, and no system needs a program for it. A recipe for Debian, Fedora, Homebrew or Nix would be a promise that somebody tries it.

## Decision

We carry one recipe, `PKGBUILD`, for Arch Linux, from which Beonux is built. CI builds, installs and removes the package on every push. It works inside a clone of this repository, because the masters are here and are not fetched twice.

For every other system, a release has an archive with the finished pictures, their licences and their credits. We add no recipe that no check runs.

## Consequences

Nobody meets a recipe of ours that stopped working unseen. Outside of Arch Linux a person unpacks the archive and chooses a picture in the settings of their desktop. A recipe for another system can join when it comes with a check that installs it.
