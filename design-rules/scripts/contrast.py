#!/usr/bin/env python3
"""Compute the WCAG contrast ratio of one or several pairs of opaque hex colors.

Usage: python3 contrast.py TEXT BACKGROUND [TEXT BACKGROUND ...]
Example: python3 contrast.py "#4B5563" "#FFFFFF" "#1D2FA8" "#C3D3C6"
Exit code: 0 if every pair passes AA for normal text, 1 if not, 2 if the input is invalid.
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
    if not args or len(args) % 2:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        pairs = [(a, b, contrast(a, b)) for a, b in zip(args[::2], args[1::2])]
    except ValueError as error:
        print(error, file=sys.stderr)
        return 2
    for a, b, ratio in pairs:
        # Truncated, never rounded up: 4.499 must not display as 4.50.
        print(f"Contrast {a} / {b}: {int(ratio * 100 + 1e-9) / 100:.2f}:1")
        for name, threshold in (("Normal text AA", 4.5), ("Large text and components AA", 3),
                                ("Normal text AAA", 7)):
            print(f"  {'PASS' if ratio >= threshold else 'FAIL'} {name} ({threshold}:1)")
    return 0 if all(ratio >= 4.5 for _, _, ratio in pairs) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
