"""Draw the 1024x1024 world-news poster for Friday 27 November 2026.

Six panels, two columns by three rows, rendered with Pillow only.
Run: python3 draw_image.py  (writes entry.png beside this file)
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
OUT = Path(__file__).with_name("entry.png")

INK = (24, 28, 38)
PAPER = (247, 243, 232)
CARD = (255, 255, 255)
MUTED = (92, 98, 110)
HEADER_BG = (18, 32, 54)
HEADER_FG = (255, 255, 255)
HEADER_ACCENT = (255, 196, 64)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
BOLD = str(FONT_DIR / "DejaVuSans-Bold.ttf")
REGULAR = str(FONT_DIR / "DejaVuSans.ttf")
COND_BOLD = str(FONT_DIR / "DejaVuSansCondensed-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


PANELS = [
    {
        "region": "EUROPE",
        "color": (36, 84, 160),
        "headline": "EU LOAN DEAL DELAYED",
        "lines": [
            "24 of 27 states back a \u20ac45bn",
            "Ukraine loan for 2027.",
            "No final deal; the 2028\u201334",
            "budget talks also stall.",
            "Leaders return in December.",
        ],
    },
    {
        "region": "UKRAINE",
        "color": (178, 44, 44),
        "headline": "155 DRONES OVERNIGHT",
        "lines": [
            "Russia launches 155 drones;",
            "110 downed or jammed,",
            "but 27 sites are hit.",
            "1 killed, 16 hurt in Zaporizhzhia.",
            "NATO jets scramble over Estonia.",
        ],
    },
    {
        "region": "MIDDLE EAST",
        "color": (196, 110, 24),
        "headline": "OIL FEARS LIFT BRENT",
        "lines": [
            "Brent holds near $96, its",
            "first weekly gain in November.",
            "Tankers are attacked in the",
            "Strait of Hormuz; the Jazan",
            "refinery is partly halted.",
        ],
    },
    {
        "region": "NEW ZEALAND",
        "color": (22, 122, 96),
        "headline": "DEADLOCKED PARLIAMENT",
        "lines": [
            "Final count: the ruling",
            "coalition holds 65 of 130",
            "seats \u2014 one short.",
            "New Opportunity Party (7)",
            "now decides who governs.",
        ],
    },
    {
        "region": "WORLD",
        "color": (122, 62, 150),
        "headline": "16 HUNGER HOTSPOTS",
        "lines": [
            "The UN warns hunger will",
            "worsen in 16 hotspots by",
            "May 2027, up from 13.",
            "Sudan and South Sudan",
            "face a risk of famine.",
        ],
    },
    {
        "region": "ASIA-PACIFIC",
        "color": (16, 116, 140),
        "headline": "TRADE BLOC GROWS",
        "lines": [
            "In Hanoi, the CPTPP opens",
            "accession talks with the",
            "UAE, Indonesia and the",
            "Philippines. The 12-member",
            "bloc could grow to 15.",
        ],
    },
]


def draw_star(draw, cx, cy, r, fill):
    import math

    points = []
    for i in range(10):
        angle = -math.pi / 2 + i * math.pi / 5
        radius = r if i % 2 == 0 else r * 0.45
        points.append((cx + radius * math.cos(angle), cy + radius * math.sin(angle)))
    draw.polygon(points, fill=fill)


def draw_icon(draw, index, x, y, color):
    """Small pictogram in a 56x56 box whose top-left corner is (x, y)."""
    if index == 0:  # ring of stars for the EU
        import math

        for i in range(12):
            angle = i * 2 * math.pi / 12
            draw_star(draw, x + 28 + 20 * math.cos(angle), y + 28 + 20 * math.sin(angle), 4, color)
    elif index == 1:  # quadcopter drone seen from above
        for cx, cy in [(12, 12), (44, 12), (12, 44), (44, 44)]:
            draw.ellipse([x + cx - 7, y + cy - 7, x + cx + 7, y + cy + 7], outline=color, width=3)
            draw.line([x + 28, y + 28, x + cx, y + cy], fill=color, width=3)
        draw.rounded_rectangle([x + 21, y + 22, x + 35, y + 34], radius=3, fill=color)
    elif index == 2:  # oil barrel with a rising tick
        draw.rounded_rectangle([x + 14, y + 8, x + 38, y + 48], radius=4, outline=color, width=4)
        draw.line([x + 14, y + 20, x + 38, y + 20], fill=color, width=3)
        draw.line([x + 14, y + 36, x + 38, y + 36], fill=color, width=3)
        draw.ellipse([x + 22, y + 24, x + 30, y + 33], fill=color)
        draw.line([x + 42, y + 42, x + 52, y + 28], fill=color, width=4)
        draw.polygon([(x + 52, y + 22), (x + 45, y + 30), (x + 54, y + 32)], fill=color)
    elif index == 3:  # parliament seat bar: 65 filled, marker at the 66 needed
        draw.rectangle([x + 4, y + 16, x + 52, y + 28], outline=color, width=3)
        draw.rectangle([x + 4, y + 16, x + 28, y + 28], fill=color)
        draw.line([x + 29, y + 10, x + 29, y + 34], fill=(200, 40, 40), width=3)
        draw.text((x + 10, y + 38), "66 wins", font=font(BOLD, 12), fill=(200, 40, 40))
    elif index == 4:  # empty bowl
        draw.arc([x + 8, y + 16, x + 48, y + 44], start=0, end=180, fill=color, width=5)
        draw.line([x + 8, y + 30, x + 48, y + 30], fill=color, width=4)
        draw.line([x + 22, y + 48, x + 34, y + 48], fill=color, width=4)
        draw.line([x + 28, y + 8, x + 28, y + 16], fill=color, width=3)
    else:  # globe with orbit arrows
        draw.ellipse([x + 10, y + 10, x + 46, y + 46], outline=color, width=4)
        draw.ellipse([x + 20, y + 10, x + 36, y + 46], outline=color, width=2)
        draw.line([x + 10, y + 28, x + 46, y + 28], fill=color, width=2)
        draw.arc([x + 2, y + 14, x + 54, y + 42], start=200, end=340, fill=color, width=3)


def main():
    img = Image.new("RGB", (SIZE, SIZE), PAPER)
    draw = ImageDraw.Draw(img)

    # Header band.
    draw.rectangle([0, 0, SIZE, 148], fill=HEADER_BG)
    draw.rectangle([0, 148, SIZE, 156], fill=HEADER_ACCENT)
    draw.text((28, 18), "WORLD NEWS", font=font(BOLD, 62), fill=HEADER_FG)
    draw.text((30, 92), "Friday 27 November 2026", font=font(BOLD, 34), fill=HEADER_ACCENT)
    sub = "Six stories that defined the day"
    sub_font = font(REGULAR, 24)
    w = draw.textlength(sub, font=sub_font)
    draw.text((SIZE - 28 - w, 100), sub, font=sub_font, fill=HEADER_FG)

    # Panel grid: two columns, three rows.
    margin, gap_x, gap_y = 24, 16, 14
    top, bottom = 172, 968
    panel_w = (SIZE - 2 * margin - gap_x) // 2
    panel_h = (bottom - top - 2 * gap_y) // 3

    region_font = font(BOLD, 19)
    headline_font = font(COND_BOLD, 28)
    body_font = font(REGULAR, 20)

    for i, panel in enumerate(PANELS):
        col, row = i % 2, i // 2
        x0 = margin + col * (panel_w + gap_x)
        y0 = top + row * (panel_h + gap_y)
        x1, y1 = x0 + panel_w, y0 + panel_h
        color = panel["color"]

        draw.rounded_rectangle([x0, y0, x1, y1], radius=14, fill=CARD, outline=(205, 200, 186), width=2)
        draw.rounded_rectangle([x0, y0, x1, y0 + 40], radius=14, fill=color)
        draw.rectangle([x0, y0 + 26, x1, y0 + 40], fill=color)
        draw.text((x0 + 16, y0 + 9), f"{i + 1}  {panel['region']}", font=region_font, fill=(255, 255, 255))

        # Headline on its own line; the pictogram sits beside the body text
        # so long headlines never collide with it.
        draw.text((x0 + 16, y0 + 54), panel["headline"], font=headline_font, fill=INK)
        draw_icon(draw, i, x1 - 76, y0 + 104, color)

        ty = y0 + 100
        for line in panel["lines"]:
            draw.text((x0 + 16, ty), line, font=body_font, fill=(52, 58, 70))
            ty += 26

    footer = "Sources: Reuters \u00b7 AP \u00b7 FAO/WFP \u00b7 NZ Electoral Commission \u00b7 CPTPP \u2014 reported 27 Nov 2026"
    footer_font = font(REGULAR, 16)
    fw = draw.textlength(footer, font=footer_font)
    draw.text(((SIZE - fw) / 2, 982), footer, font=footer_font, fill=MUTED)

    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
