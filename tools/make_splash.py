# SPDX-License-Identifier: GPL-3.0-or-later
"""LucyBridge artwork, "Ink" style: near-black, off-white Latin Modern serif, one thin LUCYLABS-gold rule.

Writes src/allset/app_template/Maya_Workflow_Kit/splash.png (1000x500) and splash_2x.png (2000x1000) with Pillow.
Fonts: tools/brand/fonts (Latin Modern, GUST Font License).
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "tools" / "brand" / "fonts"
OUT = ROOT / "src" / "allset" / "app_template" / "Maya_Workflow_Kit"
INK, PAPER, MUTED, GOLD = (18, 18, 18), (236, 233, 226), (150, 146, 138), (192, 162, 104)


def font(name, size):
    return ImageFont.truetype(str(FONTS / f"{name}.otf"), size)


def splash(s=2):
    w, h = 1000 * s, 500 * s
    img = Image.new("RGB", (w, h), INK)
    d = ImageDraw.Draw(img)
    x = 90 * s
    d.text((x, 120 * s), "L U C Y L A B S", font=font("lmromancaps10-regular", 17 * s), fill=MUTED)
    d.text((x, 142 * s), "LucyBridge", font=font("lmroman10-regular", 84 * s), fill=PAPER)
    d.line((x, 262 * s, x + 300 * s, 262 * s), fill=GOLD, width=2 * s)
    d.text((x, 280 * s), "Maya workflows, inside Blender.", font=font("lmroman10-italic", 30 * s), fill=PAPER)
    note = "Not affiliated with or endorsed by Autodesk. Maya is a trademark of Autodesk, Inc."
    d.text((x, 440 * s), note, font=font("lmroman10-regular", 13 * s), fill=MUTED)
    return img


def main():
    big = splash()
    big.save(OUT / "splash_2x.png")
    big.resize((1000, 500), Image.LANCZOS).save(OUT / "splash.png")
    print("wrote splash.png, splash_2x.png")


if __name__ == "__main__":
    main()
