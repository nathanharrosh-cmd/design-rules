#!/usr/bin/env python3
"""Compute the WCAG contrast ratio between two opaque hex colors.

Usage: python3 contrast.py "#4B5563" "#FFFFFF"
Exit code: 0 if normal text passes AA, 1 if not, 2 if the input is invalid.
"""
import re
import sys


def parse(color):
    h = color.strip().lstrip("#")
    if not re.fullmatch(r"[0-9a-fA-F]{3}|[0-9a-fA-F]{6}", h):
        raise ValueError(f"Invalid color: {color!r} (expected #RGB or #RRGGBB)")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]


def luminance(color):
    r, g, b = (c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
               for c in parse(color))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    light, dark = sorted((luminance(a), luminance(b)), reverse=True)
    return (light + 0.05) / (dark + 0.05)


def main(args):
    if len(args) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        ratio = contrast(*args)
    except ValueError as error:
        print(error, file=sys.stderr)
        return 2
    # Truncated, never rounded up: 4.499 must not display as 4.50.
    print(f"Contrast {args[0]} / {args[1]}: {int(ratio * 100 + 1e-9) / 100:.2f}:1")
    for name, threshold in (("Normal text AA", 4.5), ("Large text and components AA", 3),
                            ("Normal text AAA", 7)):
        print(f"  {'PASS' if ratio >= threshold else 'FAIL'} {name} ({threshold}:1)")
    return 0 if ratio >= 4.5 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
