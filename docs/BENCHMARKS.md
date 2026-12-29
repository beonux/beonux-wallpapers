<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# Sizes

The PNG masters:

| File | Dark | Light |
| :--- | ---: | ---: |
| Balloon | 17.2 MB | 21.2 MB |
| Peak | 13.6 MB | 17.9 MB |
| Peacock | 15.2 MB | 19.3 MB |
| Golden light | 10.9 MB | 10.7 MB |
| Boat | 16.5 MB | 20.1 MB |
| Jetty | 14.2 MB | 15.2 MB |

The JPEG copies, which are installed:

| File | Dark | Light | Closeness to the master, dark and light |
| :--- | ---: | ---: | ---: |
| Balloon | 2.7 MB | 4.0 MB | 47.7 and 46.4 dB |
| Peak | 1.3 MB | 3.1 MB | 49.0 and 44.3 dB |
| Peacock | 2.6 MB | 3.5 MB | 49.4 and 48.1 dB |
| Golden light | 3.2 MB | 2.6 MB | 47.9 and 49.4 dB |
| Boat | 2.0 MB | 3.1 MB | 48.2 and 45.8 dB |
| Jetty | 2.1 MB | 2.7 MB | 46.5 and 45.8 dB |

Closeness is the peak signal-to-noise ratio, from `magick compare -metric PSNR`. Higher is closer.

Read with `ls -l wallpapers jpeg` on 29 December 2026. One MB is a million bytes. An open picture takes 6016 × 3384 × 4 bytes, about 81 MB. How a desktop handles that is not measured yet.
