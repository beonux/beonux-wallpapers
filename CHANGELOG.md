<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# Changelog

## [0.0.1] - unreleased

### Highlights

* **Six wallpapers, each for light and dark**: 6016 by 3384 pixels, from a balloon at night to a jetty on a quiet lake.
* **Free for any use**: the pictures are under CC0 1.0, and every photographer is named.

### Changes

- Refuse a release whose tag is on a commit that is not on `main`.
- A manual: choose a picture, install the six on another Linux, and remove them.
- Refuse to release a version whose heading still says that it is not released.
- Hold every package that a check installs by its checksum.
- Refuse a form for reports that GitHub cannot read.
- Build the package in a clean Arch Linux for every push, install it and compare every picture.
- Take every size in the README from the pictures: it said 30 MB on one line and 33 MB on another. `make check` compares them, and the version in `PKGBUILD`.
- Read every command on every page of the documentation in `make check`, not only on four pages, and hold the licence of every file in CI.
- List everything that comes from other people, with a reason for each, and hold the number of packages in `make check`.
- Check every link in the Markdown files in `make check`.
- Show how to check who signed the work, with the public keys in `KEYS.asc`.
- Make the page of the sizes from the pictures, and hold each installed picture to 4.5 MB and 44 dB in `make check`.
- Hold the format of the Python code in CI, next to its style.
- Six wallpapers: balloon, peak, peacock, golden light, boat and jetty, each dark and light, 6016 by 3384 pixels.
- Credits for every photographer, with the source, the licence and the evidence. They are installed with the pictures. The finished pictures are under CC0 1.0.
- PNG masters, and JPEG copies about six times smaller, which are installed.
- A check that every file is the approved one, and a trial installation.
- Name every test after what is true when it passes, and check the names of tests and functions in `make check`.
- Keep every program within 500 lines and every function within 60, held by a test.
