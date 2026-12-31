#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau and Beonux contributors
# SPDX-License-Identifier: MIT OR Apache-2.0
#
# Build the package of this folder, install it, compare each picture, and take it away again.
# It changes the system, so it runs as root in a container of Arch Linux in CI, which is thrown away after it.
set -euo pipefail

work=$(mktemp -d)
cp -R "$(dirname "$0")/.." "$work/source"
# makepkg refuses to be root.
chown -R nobody "$work"
cd "$work/source"
runuser -u nobody -- env HOME="$work" PKGDEST="$work" makepkg
pacman -U --noconfirm "$work"/beonux-wallpapers-*.pkg.tar.*
(cd jpeg && while read -r _ name; do cmp "$name" "/usr/share/beonux/wallpapers/$name"; done < SHA256SUMS)
pacman -Qkk beonux-wallpapers
pacman -Rn --noconfirm beonux-wallpapers
test ! -e /usr/share/licenses/beonux-wallpapers
echo "Arch Linux: the package was built, installed, compared and taken away"
