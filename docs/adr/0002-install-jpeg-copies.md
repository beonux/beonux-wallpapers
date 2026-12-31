<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# 2. Install JPEG copies

Status: accepted
Written down: 2026-12-31

## Context

The masters are PNG files of 6016 by 3384 pixels. All of them together would make every download of the system larger.

## Decision

`make install` installs JPEG copies, about six times smaller. The masters stay in the repository. Each copy is held to 4.5 MB and to 44 dB against its master.

## Consequences

A changed copy needs a new version. `docs/BENCHMARKS.md` lists the size and the quality of each picture.
