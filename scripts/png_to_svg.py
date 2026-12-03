#!/usr/bin/env python3
"""Wrap a PNG image in an SVG file without changing its appearance."""

import argparse
import base64
import struct
from pathlib import Path


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_size(data: bytes) -> tuple[int, int]:
    """Return the width and height stored in a PNG's IHDR chunk."""
    if len(data) < 24 or data[:8] != PNG_SIGNATURE or data[12:16] != b"IHDR":
        raise ValueError("input is not a valid PNG file")
    return struct.unpack(">II", data[16:24])


def convert(input_path: Path, output_path: Path) -> None:
    data = input_path.read_bytes()
    width, height = png_size(data)
    encoded = base64.b64encode(data).decode("ascii")

    svg = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}">\n'
        f'  <image width="{width}" height="{height}" href="data:image/png;base64,{encoded}"/>\n'
        '</svg>\n'
    )
    output_path.write_text(svg, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Embed a PNG image in an SVG file.")
    parser.add_argument("input", type=Path, help="input .png file")
    parser.add_argument("output", type=Path, nargs="?", help="output .svg file")
    args = parser.parse_args()

    output = args.output or args.input.with_suffix(".svg")
    try:
        convert(args.input, output)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    print(f"Created {output}")


if __name__ == "__main__":
    main()
