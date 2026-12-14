#!/usr/bin/env python3
"""Convert an image into ASCII art.

Usage:
    python ascii_art.py photo.jpg
    python ascii_art.py photo.jpg --width 120 --invert
    python ascii_art.py photo.jpg --width 100 --color
    python ascii_art.py photo.jpg --output art.txt
    python ascii_art.py photo.jpg --html art.html

Requires: pip install pillow
"""

import argparse
import sys

from PIL import Image, ImageEnhance, ImageOps

# Characters ordered from darkest to lightest.
CHARSETS = {
    "standard": "@%#*+=-:. ",
    "detailed": "$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\\|()1{}[]?-_+~<>i!lI;:,\"^`'. ",
    "blocks": "█▓▒░ ",
    "simple": "#. ",
}

# Terminal characters are roughly twice as tall as they are wide,
# so we squash the image vertically to keep the proportions right.
CHAR_ASPECT = 0.5


def load_image(path):
    try:
        img = Image.open(path)
    except FileNotFoundError:
        sys.exit(f"Error: file not found: {path}")
    except Exception as exc:
        sys.exit(f"Error: could not open image ({exc})")
    # Respect camera rotation metadata and flatten transparency onto white.
    img = ImageOps.exif_transpose(img)
    if img.mode in ("RGBA", "LA", "P"):
        img = img.convert("RGBA")
        background = Image.new("RGBA", img.size, (255, 255, 255, 255))
        img = Image.alpha_composite(background, img)
    return img.convert("RGB")


def resize(img, width):
    w, h = img.size
    height = max(1, int(width * (h / w) * CHAR_ASPECT))
    return img.resize((width, height), Image.LANCZOS)


def image_to_ascii(img, width=100, charset="standard", invert=False,
                   contrast=1.2, color=False):
    chars = CHARSETS.get(charset, charset)
    if invert:
        chars = chars[::-1]

    small = resize(img, width)
    gray = ImageEnhance.Contrast(small.convert("L")).enhance(contrast)

    gray_px = gray.load()
    color_px = small.load()
    w, h = small.size
    last = len(chars) - 1

    lines = []
    for y in range(h):
        row = []
        for x in range(w):
            ch = chars[gray_px[x, y] * last // 255]
            if color:
                r, g, b = color_px[x, y]
                row.append(f"\033[38;2;{r};{g};{b}m{ch}\033[0m")
            else:
                row.append(ch)
        lines.append("".join(row))
    return "\n".join(lines)


def save_html(img, path, width, charset, invert, contrast):
    """Save a colored ASCII version as an HTML page."""
    chars = CHARSETS.get(charset, charset)
    if invert:
        chars = chars[::-1]
    small = resize(img, width)
    gray = ImageEnhance.Contrast(small.convert("L")).enhance(contrast)
    gp, cp = gray.load(), small.load()
    w, h = small.size
    last = len(chars) - 1

    rows = []
    for y in range(h):
        spans = []
        for x in range(w):
            ch = chars[gp[x, y] * last // 255]
            if ch == " ":
                ch = "&nbsp;"
            elif ch == "<":
                ch = "&lt;"
            elif ch == ">":
                ch = "&gt;"
            elif ch == "&":
                ch = "&amp;"
            r, g, b = cp[x, y]
            spans.append(f'<span style="color:rgb({r},{g},{b})">{ch}</span>')
        rows.append("".join(spans))

    html = (
        "<!doctype html><html><head><meta charset='utf-8'><title>ASCII Art</title>"
        "<style>body{background:#111;margin:0;padding:16px}"
        "pre{font-family:monospace;font-size:8px;line-height:8px;"
        "letter-spacing:0;margin:0}</style></head><body><pre>"
        + "\n".join(rows)
        + "</pre></body></html>"
    )
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)


def main():
    p = argparse.ArgumentParser(description="Convert an image to ASCII art.")
    p.add_argument("image", help="path to the input image")
    p.add_argument("-w", "--width", type=int, default=100,
                   help="output width in characters (default: 100)")
    p.add_argument("-c", "--charset", default="standard",
                   help=f"one of {', '.join(CHARSETS)} or your own string, "
                        "ordered dark to light (default: standard)")
    p.add_argument("-i", "--invert", action="store_true",
                   help="invert brightness (use for light text on dark terminals)")
    p.add_argument("--contrast", type=float, default=1.2,
                   help="contrast boost, 1.0 = none (default: 1.2)")
    p.add_argument("--color", action="store_true",
                   help="colorize terminal output (24-bit ANSI)")
    p.add_argument("-o", "--output", help="save plain-text art to this file")
    p.add_argument("--html", help="save a colored HTML version to this file")
    args = p.parse_args()

    if args.width < 1:
        sys.exit("Error: --width must be at least 1")

    img = load_image(args.image)

    if args.html:
        save_html(img, args.html, args.width, args.charset,
                  args.invert, args.contrast)
        print(f"Saved HTML to {args.html}")

    if args.output:
        art = image_to_ascii(img, args.width, args.charset,
                             args.invert, args.contrast, color=False)
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(art + "\n")
        print(f"Saved text to {args.output}")
    elif not args.html:
        print(image_to_ascii(img, args.width, args.charset,
                             args.invert, args.contrast, args.color))


if __name__ == "__main__":
    main()