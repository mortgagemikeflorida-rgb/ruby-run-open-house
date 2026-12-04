"""Facebook/link share image, 1200x630. Photo stays the subject; the facts sit beside it."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "public" / "images" / "exterior-front.jpg"
OUT = ROOT / "public" / "images" / "og-share.jpg"

W, H = 1200, 630
PANEL = 508
ACCENT = 8
RULE = 3

INK = (14, 36, 28)
RUBY = (226, 59, 78)
GOLD = (212, 180, 131)
IVORY = (247, 244, 238)
MUTED = (214, 206, 190)

FONT = Path(r"C:\Windows\Fonts")


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONT / name), size)


def tracked(draw: ImageDraw.ImageDraw, text: str, xy, face, fill, gap: int) -> None:
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=face, fill=fill)
        x += face.getlength(ch) + gap


def cover(src: Image.Image, width: int, height: int) -> Image.Image:
    scale = max(width / src.width, height / src.height)
    resized = src.resize((round(src.width * scale), round(src.height * scale)), Image.Resampling.LANCZOS)
    left = max(0, (resized.width - width) // 2)
    top = max(0, (resized.height - height) // 2 - 18)
    return resized.crop((left, top, left + width, top + height))


def main() -> None:
    photo = cover(Image.open(SRC).convert("RGB"), W - PANEL - ACCENT - RULE, H)
    card = Image.new("RGB", (W, H), INK)
    card.paste(photo, (PANEL + ACCENT + RULE, 0))

    draw = ImageDraw.Draw(card)
    draw.rectangle((0, 0, ACCENT, H), fill=RUBY)
    draw.rectangle((PANEL + ACCENT, 0, PANEL + ACCENT + RULE, H), fill=GOLD)

    kicker = font("segoeuib.ttf", 20)
    address = font("georgiab.ttf", 54)
    town = font("segoeuib.ttf", 28)
    when = font("segoeui.ttf", 26)
    price = font("segoeuib.ttf", 32)
    specs = font("segoeui.ttf", 22)

    x = ACCENT + 40
    y = 118
    tracked(draw, "HOLIDAY OPEN HOUSE", (x, y), kicker, GOLD, 3)
    y += 52
    draw.text((x, y), "4031 Ruby Run", font=address, fill=RUBY)
    y += 72
    draw.text((x, y), "Haines City, Florida", font=town, fill=IVORY)
    y += 52
    draw.rectangle((x, y, x + 72, y + 2), fill=GOLD)
    y += 28
    draw.text((x, y), "Saturday, December 5", font=when, fill=IVORY)
    y += 38
    draw.text((x, y), "11:00 AM – 1:00 PM", font=when, fill=IVORY)
    y += 52
    draw.text((x, y), "$299,999", font=price, fill=GOLD)
    y += 44
    draw.text((x, y), "3 bed  ·  2 bath  ·  1,509 sq ft", font=specs, fill=MUTED)

    card.save(OUT, "JPEG", quality=90, optimize=True, progressive=True)
    print(OUT)


if __name__ == "__main__":
    main()
