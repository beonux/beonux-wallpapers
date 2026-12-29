# Maintainer: Sebastien Rousseau <contact@beonux.com>
pkgname=beonux-wallpapers
pkgver=0.0.1
pkgrel=1
pkgdesc='Five wallpapers for Beonux, each for dark and light'
arch=('any')
url='https://github.com/beonux/beonux-wallpapers'
license=('CC0-1.0 AND (MIT OR Apache-2.0)')

package() {
    cd "$startdir"
    make install DESTDIR="$pkgdir"
}
