#!/usr/bin/env python3
"""Hand-drawn 16x16 pixel-art icons (RGBA PNG).

Each icon is defined as a 16-row grid of characters:
  '.' transparent, 'W' white, 'K' deep brown #3A2A12, 'A' gold accent.
Running the script renders all icons to ./out, plus a contact sheet
and a zoom strip for inspection.

No dependencies beyond Pillow:  pip install pillow
"""
import os
from PIL import Image, ImageDraw, ImageFont

OUT = os.environ.get("PIXEL_ICONS_OUT") or os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "out")
os.makedirs(OUT, exist_ok=True)

W = (255, 255, 255, 255)
K = (58, 42, 18, 255)      # deep brown #3A2A12
A = (255, 211, 77, 255)    # gold accent #FFD34D
PAL = {'.': None, 'W': W, 'K': K, 'A': A}

ICONS = {
    # key: (label, tile color, grid)
    "rocket": ("Rocket", "#7C3AED", [
        "................",
        "......KK........",
        ".....KWWK.......",
        ".....KWWK.......",
        "....KWWWWK......",
        "....KWWWWK......",
        "...KWWWWWWK.....",
        "...KWWKKWWK.....",
        "...KWWWWWWK.....",
        "...KWWWWWWK.....",
        "..KWWWWWWWWK....",
        "..KWKWWWWKWK....",
        "..KWKWWWWKWK....",
        "..K.KWWWWK.K....",
        "....KWWWWK......",
        "....KAAAAK......",
    ]),
    "star": ("Star", "#F5A623", [
        "................",
        ".......KK.......",
        "......KWWK......",
        "......KWWK......",
        "..KKKKWWWWKKKK..",
        "..KWWWWWWWWWWK..",
        "...KWWWWWWWWK...",
        "....KWWWWWWK....",
        "....KWWWWWWK....",
        "...KWWWWWWWWK...",
        "...KWWK..KWWK...",
        "..KWWK....KWWK..",
        "..KWK......KWK..",
        "..KK........KK..",
        "................",
        "................",
    ]),
    "heart": ("Heart", "#F4603E", [
        "................",
        "..KKK....KKK....",
        ".KWWWWK.KWWWWK..",
        ".KWWWWWWWWWWWK..",
        ".KWWWWWWWWWWWK..",
        "..KWWWWWWWWWWK..",
        "..KWWWWWWWWWWK..",
        "...KWWWWWWWWK...",
        "....KWWWWWWK....",
        ".....KWWWWK.....",
        "......KWWK......",
        ".......KK.......",
        "................",
        "................",
        "................",
        "................",
    ]),
    "bolt": ("Bolt", "#F0B90B", [
        "................",
        ".........KKK....",
        "........KWWWK...",
        "........KWWK....",
        ".......KWWK.....",
        "......KWWK......",
        ".....KWWKKKK....",
        ".....KWWWWWWK...",
        "....KWWWWWWK....",
        "....KWWWWK......",
        "...KWWWK........",
        "...KWWK.........",
        "..KWWK..........",
        "..KWK...........",
        "..KK............",
        "................",
    ]),
    "crown": ("Crown", "#B7791F", [
        "................",
        "..KK........KK..",
        "..KWK......KWK..",
        "..KWK......KWK..",
        "..KWKK....KKWK..",
        "..KWWKKKKKWWK...",
        "..KWWWWWWWWWWK..",
        "..KWWWWWWWWWWK..",
        "..KWKWKWWKWKWK..",
        "..KWKWWWWWWKWK..",
        "..KWWWWWWWWWWK..",
        "..KKKKKKKKKKKK..",
        "................",
        "................",
        "................",
        "................",
    ]),
    "gem": ("Gem", "#229ED9", [
        "................",
        ".....KKKKKK.....",
        "....KWWWWWWK....",
        "...KWWWWWWWWK...",
        "..KWWWWWWWWWWK..",
        "..KWWKWWWWKWWK..",
        "..KWKWKWWKWKWK..",
        "...KWKWWWWKWK...",
        "...KWKWKKWKWK...",
        "....KWKWWKWK....",
        "....KWWKWWK.....",
        ".....KWKWK......",
        "......KWK.......",
        ".......K........",
        "................",
        "................",
    ]),
    "music": ("Music", "#10A37F", [
        "................",
        ".......KKKK.....",
        "......KWWWWK....",
        "......KWWWWK....",
        "......KWWK......",
        "......KWWK......",
        "......KWWK......",
        "......KWWK......",
        "......KWWK......",
        "......KWWK......",
        ".....KWWK.......",
        "....KWWWWK......",
        "...KWWWWWWK.....",
        "...KWWWWWWK.....",
        "....KKKKKK......",
        "................",
    ]),
    "camera": ("Camera", "#3861FB", [
        "................",
        "................",
        ".....KKKK.......",
        "....KWWWWK......",
        "..KKKKKKKKKKK...",
        "..KWWWWWWWWWWK..",
        "..KWKKKKKKKWK...",
        "..KWKWWWWWWKWK..",
        "..KWKWWKWWKWK...",
        "..KWKWWWWWWKWK..",
        "..KWKKKKKKKWK...",
        "..KWWWWWWWWWWK..",
        "..KKKKKKKKKKKK..",
        "................",
        "................",
        "................",
    ]),
    "compass": ("Compass", "#2AA79B", [
        "................",
        "......KKKK......",
        "....KKWWWWKK....",
        "...KWWWWWWWWK...",
        "..KWWWWWWWWWWK..",
        "..KWWWWWWWWWWK..",
        "..KWWWWWAAWWWK..",
        "..KWWWWAAWWWWK..",
        "..KWWWAAWWWWWK..",
        "..KWWWWWWWWWWK..",
        "..KWWWWWWWWWWK..",
        "...KWWWWWWWWK...",
        "....KKWWWWKK....",
        "......KKKK......",
        "................",
        "................",
    ]),
    "key": ("Key", "#E8890C", [
        "................",
        "....KKKKKK......",
        "...KWWWWWWK.....",
        "...KWKWWKWK.....",
        "...KWWWWWWK.....",
        "....KKKKKK......",
        "......KWK.......",
        "......KWK.......",
        "......KWK.......",
        "......KWK.KK....",
        "......KWK.KWK...",
        "......KWK.KWK...",
        "......KWK..KK...",
        "......KWK.......",
        "......KK........",
        "................",
    ]),
}


def render(grid):
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    px = img.load()
    for y, row in enumerate(grid):
        assert len(row) == 16, f"row {y} len {len(row)}: {row!r}"
        for x, ch in enumerate(row):
            c = PAL.get(ch)
            if c:
                px[x, y] = c
    assert len(grid) == 16
    return img


def hex2rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def main():
    imgs = {}
    for key, (label, tile, grid) in ICONS.items():
        img = render(grid)
        img.save(os.path.join(OUT, f"{key}.png"))
        imgs[key] = img

    # contact sheet: 5 x 2, each cell = 40px tile (icon 32px centred)
    # + name below; warm paper background.
    font = ImageFont.load_default()
    cell_w, cell_h = 110, 96
    sheet = Image.new("RGB", (cell_w * 5 + 20, cell_h * 2 + 20), (255, 251, 241))
    d = ImageDraw.Draw(sheet)
    for i, (key, (label, tile, grid)) in enumerate(ICONS.items()):
        cx = 10 + (i % 5) * cell_w
        cy = 10 + (i // 5) * cell_h
        d.rounded_rectangle([cx + 30, cy, cx + 70, cy + 40], radius=12,
                            fill=hex2rgb(tile))
        icon = imgs[key].resize((32, 32), Image.NEAREST)
        sheet.paste(icon, (cx + 34, cy + 4), icon)
        tw = d.textlength(label, font=font)
        d.text((cx + 55 - tw / 2, cy + 48), label, fill=(58, 42, 18), font=font)
        d.text((cx + 55 - 14, cy + 64), key, fill=(150, 130, 100), font=font)
    sheet = sheet.resize((sheet.width * 2, sheet.height * 2), Image.NEAREST)
    sheet.save(os.path.join(OUT, "contact-sheet.png"))

    # zoom strip: each icon at 96px on white, for detail inspection
    zoom = Image.new("RGB", (22 + 10 * 106, 112), (255, 255, 255))
    dz = ImageDraw.Draw(zoom)
    for i, (key, (label, tile, grid)) in enumerate(ICONS.items()):
        icon = imgs[key].resize((96, 96), Image.NEAREST)
        zoom.paste(icon, (11 + i * 106, 8), icon)
    zoom.save(os.path.join(OUT, "zoom.png"))
    print("wrote", sorted(os.listdir(OUT)))


if __name__ == "__main__":
    main()
