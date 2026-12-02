# Pixel Icons

Hand-drawn 16×16 pixel-art category icons, rendered to transparent PNGs
with a tiny Python script. No design tools, no image assets — every icon
is a 16-row character grid in `icons.py`.

![contact sheet](out/contact-sheet.png)

## The set

| key | icon | tile |
| --- | --- | --- |
| `rocket` | rocket with gold flame | `#7C3AED` |
| `star` | five-point star | `#F5A623` |
| `heart` | heart | `#F4603E` |
| `bolt` | lightning bolt | `#F0B90B` |
| `crown` | crown | `#B7791F` |
| `gem` | cut gemstone | `#229ED9` |
| `music` | eighth note | `#10A37F` |
| `camera` | camera | `#3861FB` |
| `compass` | compass with gold needle | `#2AA79B` |
| `key` | key | `#E8890C` |

Palette is shared across the family: white `#FFFFFF`, deep brown
`#3A2A12` outlines, gold `#FFD34D` accent. Transparent background, so
each icon sits on any coloured tile.

## Use

```bash
pip install pillow
python3 icons.py
```

Writes one PNG per icon to `out/`, plus `contact-sheet.png` (5×2 preview
with names and tile colours) and `zoom.png` (each icon at 96px for detail
inspection). Set `PIXEL_ICONS_OUT` to change the output directory.

## Add your own

Add a 16×16 grid to `ICONS` in `icons.py`:

```python
"rocket": ("Rocket", "#7C3AED", [
    "................",
    # ... 16 rows of '.', 'W', 'K', 'A'
]),
```

Keep the family rules: 1px dark outline, white fill, gold only for the
one accent detail, and check the contact sheet at native scale before
shipping.

## License

MIT.
