<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# How the pieces fit

```mermaid
flowchart LR
    PHOTO["<b>Photo or drawing</b><br/>data/wallpapers.toml"]:::ingress
    FILES["<b>Approved pictures</b><br/>wallpapers/ and jpeg/"]:::storage
    CHECK["<b>Check</b><br/>scripts/check.py"]:::security
    USE["<b>Computer</b><br/>make install"]:::control
    PHOTO --> FILES
    FILES --> CHECK
    CHECK --> USE
    classDef ingress fill:#E8F0FE,stroke:#1D4ED8,stroke-width:2px,color:#0F172A
    classDef control fill:#FEF3E2,stroke:#9A4A00,stroke-width:2px,color:#0F172A
    classDef security fill:#E7F6EC,stroke:#166534,stroke-width:2px,color:#0F172A
    classDef storage fill:#EEF2F6,stroke:#334155,stroke-width:2px,color:#0F172A
```

Figure 1. The way of a wallpaper, from its source to a computer.

**Legend:** blue is where a picture comes from, grey is what we keep, green is a check, amber is where it goes. A solid line shows the order.

**Terms & units:** Fingerprint: a number that changes when a file changes (SHA-256). CC0: Creative Commons Zero, a licence that lets anyone use a work.

The pictures are finished work, approved by eye. The check does not judge them. It makes sure that a file is the approved one, has both sides, and names its source.

The masters are PNG files in `wallpapers/`. `make jpeg` makes the copies in `jpeg/`, about six times smaller, and `make install` installs those.

The program that prepared the pictures is not here yet. It needs NumPy and ImageMagick, and a new dependency needs the owner's approval.
