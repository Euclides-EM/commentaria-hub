#!/usr/bin/env python3
"""Apply measured or explicit affine corrections to ALTO coordinates.

For this repository's image overlay, ALTO coordinates should be in the same
coordinate system as the original page images. Use --match-images to scale each
ALTO file from its current Page WIDTH/HEIGHT to its paired PNG dimensions.
"""

from __future__ import annotations

import argparse
import struct
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


PAIR_ATTRS = {"BASELINE", "POINTS"}


def png_size(path: Path) -> tuple[int, int]:
    with path.open("rb") as f:
        header = f.read(24)
    if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n" or header[12:16] != b"IHDR":
        raise ValueError(f"{path} is not a PNG file")
    return struct.unpack(">II", header[16:24])


def transform_pos(value: str, scale: float, delta: float) -> str:
    return str(int(round(float(value) * scale + delta)))


def transform_size(value: str, scale: float) -> str:
    return str(max(0, int(round(float(value) * scale))))


def transform_pairs(value: str, x_scale: float, y_scale: float, dx: float, dy: float) -> str:
    parts = value.split()
    if len(parts) % 2 != 0:
        raise ValueError(f"expected an even number of coordinate values, got: {value!r}")

    transformed: list[str] = []
    for i in range(0, len(parts), 2):
        transformed.append(transform_pos(parts[i], x_scale, dx))
        transformed.append(transform_pos(parts[i + 1], y_scale, dy))
    return " ".join(transformed)


def find_page(root: ET.Element) -> ET.Element:
    for elem in root.iter():
        if elem.tag.rsplit("}", 1)[-1] == "Page":
            return elem
    raise ValueError("ALTO file has no Page element")


def image_path_for(alto_file: Path, images_dir: Path) -> Path:
    return images_dir / f"{alto_file.parent.name}.png"


def fix_alto_file(
    alto_file: Path,
    dry_run: bool,
    x_scale: float,
    y_scale: float,
    dx: float,
    dy: float,
    page_dimensions: bool,
) -> tuple[bool, str]:
    ET.register_namespace("", "http://www.loc.gov/standards/alto/ns-v4#")
    ET.register_namespace("xsi", "http://www.w3.org/2001/XMLSchema-instance")
    tree = ET.parse(alto_file)
    root = tree.getroot()
    page = find_page(root)

    if x_scale == 1 and y_scale == 1 and dx == 0 and dy == 0:
        return False, "no correction requested"

    for elem in root.iter():
        is_page = elem is page
        if "HPOS" in elem.attrib:
            elem.attrib["HPOS"] = transform_pos(elem.attrib["HPOS"], x_scale, dx)
        if "VPOS" in elem.attrib:
            elem.attrib["VPOS"] = transform_pos(elem.attrib["VPOS"], y_scale, dy)
        if "WIDTH" in elem.attrib and (page_dimensions or not is_page):
            elem.attrib["WIDTH"] = transform_size(elem.attrib["WIDTH"], x_scale)
        if "HEIGHT" in elem.attrib and (page_dimensions or not is_page):
            elem.attrib["HEIGHT"] = transform_size(elem.attrib["HEIGHT"], y_scale)

        for attr in PAIR_ATTRS:
            if attr in elem.attrib:
                elem.attrib[attr] = transform_pairs(elem.attrib[attr], x_scale, y_scale, dx, dy)

    if not dry_run:
        tree.write(alto_file, encoding="utf-8", xml_declaration=True)

    return True, f"x={x_scale:g}*x{dx:+g}, y={y_scale:g}*y{dy:+g}"


def match_image_alto_file(alto_file: Path, image_file: Path, dry_run: bool) -> tuple[bool, str]:
    ET.register_namespace("", "http://www.loc.gov/standards/alto/ns-v4#")
    ET.register_namespace("xsi", "http://www.w3.org/2001/XMLSchema-instance")
    tree = ET.parse(alto_file)
    root = tree.getroot()
    page = find_page(root)

    alto_width = int(page.attrib["WIDTH"])
    alto_height = int(page.attrib["HEIGHT"])
    image_width, image_height = png_size(image_file)
    if (alto_width, alto_height) == (image_width, image_height):
        return False, f"already matches {image_width}x{image_height}"

    x_scale = image_width / alto_width
    y_scale = image_height / alto_height
    did_change, message = fix_alto_file(
        alto_file,
        dry_run=dry_run,
        x_scale=x_scale,
        y_scale=y_scale,
        dx=0,
        dy=0,
        page_dimensions=True,
    )
    if not did_change:
        return False, message
    return True, f"{alto_width}x{alto_height} -> {image_width}x{image_height}"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Apply a uniform coordinate correction to ALTO files."
    )
    parser.add_argument(
        "--alto-dir",
        type=Path,
        default=Path("ocrflow/store/data/transcriptions/Venice_1482"),
        help="Directory containing page-XXXX/original.xml ALTO files.",
    )
    parser.add_argument("--x-scale", type=float, default=1.0, help="Scale x positions and widths.")
    parser.add_argument("--y-scale", type=float, default=1.0, help="Scale y positions and heights.")
    parser.add_argument("--dx", type=float, default=0.0, help="Add this many ALTO units to x positions.")
    parser.add_argument("--dy", type=float, default=0.0, help="Add this many ALTO units to y positions.")
    parser.add_argument(
        "--page-dimensions",
        action="store_true",
        help="Also scale Page WIDTH/HEIGHT. Leave off for simple overlay indentation fixes.",
    )
    parser.add_argument(
        "--match-images",
        action="store_true",
        help="For each ALTO, scale coordinates and Page dimensions to its matching PNG size.",
    )
    parser.add_argument(
        "--images-dir",
        type=Path,
        default=Path("/Users/mia/dev/devenv/euclides/0726/store/data/ds_dyafps/imgs"),
        help="Directory containing page-XXXX.png images for --match-images.",
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Rewrite ALTO files in place. Without this flag, only report what would change.",
    )
    args = parser.parse_args()

    alto_files = sorted(args.alto_dir.glob("page-*/original.xml"))
    if not alto_files:
        print(f"No ALTO files found under {args.alto_dir}", file=sys.stderr)
        return 1

    changed = 0
    missing = 0
    failed = 0
    for alto_file in alto_files:
        try:
            if args.match_images:
                image_file = image_path_for(alto_file, args.images_dir)
                if not image_file.exists():
                    missing += 1
                    print(f"MISS {alto_file}: no image at {image_file}")
                    continue
                did_change, message = match_image_alto_file(
                    alto_file,
                    image_file,
                    dry_run=not args.apply,
                )
            else:
                did_change, message = fix_alto_file(
                    alto_file,
                    dry_run=not args.apply,
                    x_scale=args.x_scale,
                    y_scale=args.y_scale,
                    dx=args.dx,
                    dy=args.dy,
                    page_dimensions=args.page_dimensions,
                )
        except Exception as exc:
            failed += 1
            print(f"FAIL {alto_file}: {exc}", file=sys.stderr)
            continue

        if did_change:
            changed += 1
            verb = "FIX" if args.apply else "WOULD FIX"
            print(f"{verb} {alto_file}: {message}")

    mode = "applied" if args.apply else "dry-run"
    print(f"{mode}: {changed} change(s), {missing} missing image(s), {failed} failure(s)")
    return 1 if missing or failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
