#!/usr/bin/env python3
"""Product Photo Prompt Formula — make.fun entry.

Writes entry.txt: a fill-in AI image-prompt template whose photography
decisions (angle, lens, lighting, background, style) are locked, plus
one filled example for a 30ml serum bottle. Deterministic: every run
writes byte-identical output.
"""

import os
from pathlib import Path

INSTRUCTION = "Fill brackets only; keep locked decisions unchanged:"

# Only the bracketed slots change per product; every photography
# decision (angle, lens, aperture, lighting temperature/positions,
# shadow, style, negatives) stays locked. v2: shorter than v1 and
# the example no longer copies this template word for word.
TEMPLATE = (
    'Template: "[PRODUCT+size+material+color], label facing camera, '
    "centered hero filling 70% of 4:5 frame, 45° three-quarter "
    "slightly above, 85mm lens, f/8, on matte [SURFACE] pedestal, "
    "seamless [BACKGROUND] cyclorama, 5600K softbox upper-left at "
    "45°, white bounce card fill right, rim light, soft contact "
    "shadow, blurred [PROP] behind, premium minimal e-commerce "
    "style, true color, sharp label, clean reflections; no hands, "
    'added text, watermark, clutter, distortion."'
)

# Slots filled for one small product: a 30ml serum bottle, chosen
# because glass, liquid, cap and label are the hard case for image
# generators. Compact on purpose: concrete fills, then the locked
# decisions are repeated by reference, not copied out again.
EXAMPLE = (
    'Example: "30ml amber glass vitamin C serum bottle, matte black '
    "dropper cap, cream label, travertine pedestal, warm ivory "
    "backdrop, blurred orange slice; repeat template angle, lens, "
    'lighting, style and negatives unchanged."'
)

ENTRY = "\n".join([INSTRUCTION, TEMPLATE, EXAMPLE]) + "\n"


def output_path() -> Path:
    """entry.txt inside $MAKEFUN_OUTPUT_DIR, else the current directory."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd())
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def check_entry(text: str) -> None:
    """Brief caps formula plus example under 120 words; v2 holds ≤100."""
    words = len(text.split())
    if words > 100:
        raise ValueError(f"entry is {words} words; v2 limit is 100")
    for slot in ("[PRODUCT+size+material+color]", "[SURFACE]", "[BACKGROUND]", "[PROP]"):
        if slot not in text:
            raise ValueError(f"template lost its {slot} slot")


def main() -> None:
    check_entry(ENTRY)
    with open(output_path(), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
