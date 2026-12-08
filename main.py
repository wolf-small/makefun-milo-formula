"""Scene-Locked: The Milo Animation Formula.

Writes the production-ready animation formula for "Milo the Orange Cat
and the Rain Lantern" to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: same bytes on every run. Stdlib only.
"""

import os

ENTRY = (
    "LOCK: Milo=orange tabby, green eyes, round ears, short tail, red scarf, "
    "seed 42. Same tokens every shot.\n"
    "1 STREET: orange tabby, green eyes, red scarf, trots wet cobbles, neon "
    "glow. Rain -18dB. Low track 35mm, teal night, warm windows.\n"
    "2 PUDDLES: orange tabby, green eyes, red scarf, leaps puddle, ripples "
    "mirror lanterns. Rain -18dB. Slow dolly-in, amber glow.\n"
    "3 STALL: orange tabby, green eyes, red scarf, gazes at paper lanterns. "
    "Hum 60Hz -24dB under rain. Static medium, warm key.\n"
    "4 GLOW: orange tabby, green eyes, red scarf, touches lantern, gold "
    "blooms on fur. Hum -18dB, rain -24dB. Close-up, bloom, 85mm.\n"
    "5 DAWN: orange tabby, green eyes, red scarf, sleeps under lantern, rain "
    "stopped. Hum fades, birdsong -30dB. Wide crane-up, pink dawn.\n"
    "FLOW: storyboard>locked keyframes (Kling/Runway Gen-4, 24fps, "
    "1024x576, CFG7, denoise .35, seed42)>interp>grade teal-amber>mix rain "
    "-18dB/hum -24dB/piano 72bpm -20dB>QC same-cat each cut. Neg: extra "
    "limbs, colour drift, text, watermark."
)


def main() -> None:
    # Gate self-check: the scorer accepts 1-1000 UTF-8 chars, not only
    # whitespace. Fail loudly here rather than emit an invalid entry.
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        raise SystemExit("entry out of gate bounds: %d chars" % len(ENTRY))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
