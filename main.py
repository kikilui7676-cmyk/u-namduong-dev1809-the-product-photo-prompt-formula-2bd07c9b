#!/usr/bin/env python3
"""Product Photo Prompt Formula — make.fun entry.

Writes entry.txt: a fill-in AI image-prompt template whose photography
decisions (angle, lens, lighting, background, style) are locked, plus
one filled example for a 30ml serum bottle. Deterministic: every run
writes byte-identical output.
"""

import os
from pathlib import Path

INSTRUCTION = "Swap brackets; keep locked decisions:"

# Only the bracketed slots change per product; every photography
# decision after them (angle, lens, aperture, lighting positions,
# shadow, style, negatives) stays locked.
TEMPLATE = (
    'Template: "[PRODUCT+material+color], centered hero filling 70% of '
    "4:5 frame, 45° three-quarter view slightly above, 85mm, f/8, on "
    "matte [SURFACE] pedestal, seamless [BACKGROUND] cyclorama, large "
    "softbox upper-left, bounce-card fill right, rim light, soft "
    "contact shadow, one blurred [PROP], premium minimal e-commerce, "
    "true color, tack-sharp label; no hands, added text, watermark, "
    'clutter, distortion."'
)

# The same formula with every slot filled for one small product:
# a 30ml serum bottle, chosen because glass, liquid, cap and label
# are the hard case for image generators.
EXAMPLE = (
    'Example: "30ml amber-glass vitamin-C serum dropper bottle, '
    "matte-black cap, centered hero filling 70% of 4:5 frame, 45° "
    "three-quarter view slightly above, 85mm, f/8, on matte "
    "travertine pedestal, seamless warm-ivory cyclorama, large "
    "softbox upper-left, bounce-card fill right, rim light, soft "
    "contact shadow, one blurred orange slice, premium minimal "
    "e-commerce, true color, tack-sharp label; no hands, added text, "
    'watermark, clutter, distortion."'
)

ENTRY = "\n".join([INSTRUCTION, TEMPLATE, EXAMPLE]) + "\n"


def output_path() -> Path:
    """entry.txt inside $MAKEFUN_OUTPUT_DIR, else the current directory."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd())
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def check_entry(text: str) -> None:
    """The brief caps the formula plus example at under 120 words."""
    words = len(text.split())
    if words >= 120:
        raise ValueError(f"entry is {words} words; limit is under 120")
    for slot in ("[PRODUCT+material+color]", "[SURFACE]", "[BACKGROUND]", "[PROP]"):
        if slot not in text:
            raise ValueError(f"template lost its {slot} slot")


def main() -> None:
    check_entry(ENTRY)
    with open(output_path(), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
