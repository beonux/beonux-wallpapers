<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# 1. Give the finished pictures away

Status: accepted
Written down: 2026-12-31

## Context

The wallpapers start from photos that their photographers gave to everyone. People should not have to ask what they may do with the result.

## Decision

The finished pictures are under Creative Commons Zero 1.0, chosen by the owner. The code is under MIT or Apache 2.0. `data/wallpapers.toml` keeps the photographer, the source, the licence and the evidence for each photo, although the licence does not ask for it.

## Consequences

A photo with any other licence cannot be used. `scripts/check.py` refuses a picture without its record.
