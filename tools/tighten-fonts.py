"""Makes Surkh Sans: IBM Plex Sans with every letter set a little closer, as Blood's Mac window has no letter spacing.

The OFL reserves the name "Plex", so the changed files carry another one.

    uv run --with fonttools python tools/tighten-fonts.py <folder with IBMPlexSans-*.ttf>
"""
import sys
from pathlib import Path

from fontTools.ttLib import TTFont

TIGHTER = 12  # units of 1000, so 0.012 em
STYLES = ["Regular", "SemiBold", "Italic", "SemiBoldItalic"]

source = Path(sys.argv[1])
target = Path(__file__).resolve().parent.parent / "assets" / "fonts"
for style in STYLES:
    font = TTFont(source / f"IBMPlexSans-{style}.ttf")
    metrics = font["hmtx"].metrics
    for glyph, (advance, side) in metrics.items():
        # Marks have no width of their own and stay that way.
        if advance > TIGHTER:
            metrics[glyph] = (advance - TIGHTER, side)
    for record in font["name"].names:
        if record.nameID in (1, 3, 4, 6, 16, 18, 21):
            text = record.toUnicode().replace("IBM Plex Sans", "Surkh Sans").replace("IBMPlexSans", "SurkhSans")
            record.string = text
    # The signature no longer matches the file.
    if "DSIG" in font:
        del font["DSIG"]
    font.save(target / f"SurkhSans-{style}.ttf")
