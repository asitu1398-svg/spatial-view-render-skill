#!/usr/bin/env python3
"""Create source/render comparison sheets for geometry review."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont, ImageOps
except ImportError as exc:
    raise SystemExit(
        "Pillow is required. Install it with the active Python package manager."
    ) from exc


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create side-by-side, overlay, and grid review images."
    )
    parser.add_argument(
        "--pair",
        nargs=3,
        action="append",
        metavar=("LABEL", "SOURCE", "RENDER"),
        required=True,
        help="Label and two image paths. Repeat for each view.",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        required=True,
        help="Directory for review images.",
    )
    parser.add_argument(
        "--review-height",
        type=int,
        default=1200,
        help="Maximum image-panel height in comparison sheets.",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Fail when source and render aspect ratios differ by more than 1%%.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing review images.",
    )
    return parser.parse_args()


def safe_label(label: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9._-]+", "-", label).strip("-._")
    return cleaned or "view"


def load_rgb(path: Path) -> Image.Image:
    if not path.is_file():
        raise FileNotFoundError(f"Image not found: {path}")
    try:
        with Image.open(path) as opened:
            image = ImageOps.exif_transpose(opened)
            if image.mode in {"RGBA", "LA"}:
                background = Image.new("RGB", image.size, "white")
                alpha = image.getchannel("A")
                background.paste(image.convert("RGB"), mask=alpha)
                return background
            return image.convert("RGB")
    except Exception as exc:
        raise ValueError(f"Could not read image {path}: {exc}") from exc


def font(size: int) -> ImageFont.ImageFont:
    candidates = [
        Path(r"C:\Windows\Fonts\arial.ttf"),
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
    ]
    for candidate in candidates:
        if candidate.is_file():
            return ImageFont.truetype(str(candidate), size=size)
    return ImageFont.load_default()


def fit_height(image: Image.Image, target_height: int) -> Image.Image:
    if image.height <= target_height:
        return image.copy()
    width = max(1, round(image.width * target_height / image.height))
    return image.resize((width, target_height), Image.Resampling.LANCZOS)


def draw_labeled_copy(image: Image.Image, label: str) -> Image.Image:
    copy = image.copy()
    draw = ImageDraw.Draw(copy)
    text_font = font(max(18, round(copy.height * 0.028)))
    padding = max(8, round(copy.height * 0.012))
    bbox = draw.textbbox((0, 0), label, font=text_font)
    label_width = bbox[2] - bbox[0]
    label_height = bbox[3] - bbox[1]
    draw.rectangle(
        (0, 0, label_width + 2 * padding, label_height + 2 * padding),
        fill=(255, 255, 255),
        outline=(30, 30, 30),
        width=1,
    )
    draw.text((padding, padding), label, fill=(20, 20, 20), font=text_font)
    return copy


def make_comparison(
    source: Image.Image, render: Image.Image, label: str, height: int
) -> Image.Image:
    left = draw_labeled_copy(fit_height(source, height), f"{label} / source")
    right = draw_labeled_copy(fit_height(render, height), f"{label} / render")
    gap = 24
    canvas = Image.new(
        "RGB",
        (left.width + gap + right.width, max(left.height, right.height)),
        (236, 236, 232),
    )
    canvas.paste(left, (0, 0))
    canvas.paste(right, (left.width + gap, 0))
    return canvas


def make_overlay(source: Image.Image, render: Image.Image) -> Image.Image:
    matched = render.resize(source.size, Image.Resampling.LANCZOS)
    return Image.blend(source.convert("RGB"), matched.convert("RGB"), 0.5)


def make_grid(image: Image.Image, label: str) -> Image.Image:
    base = image.convert("RGB").copy()
    overlay = Image.new("RGBA", base.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    line_color = (220, 35, 35, 145)
    line_width = max(1, round(min(base.size) / 1000))
    grid_font = font(18)
    for index in range(1, 10):
        x = round(base.width * index / 10)
        y = round(base.height * index / 10)
        draw.line((x, 0, x, base.height), fill=line_color, width=line_width)
        draw.line((0, y, base.width, y), fill=line_color, width=line_width)
    for index in range(1, 10):
        x = round(base.width * index / 10)
        y = round(base.height * index / 10)
        draw.text(
            (x + 4, 4),
            f"{index / 10:.1f}",
            fill=(220, 35, 35, 230),
            font=grid_font,
        )
        draw.text(
            (4, y + 2),
            f"{index / 10:.1f}",
            fill=(220, 35, 35, 230),
            font=grid_font,
        )
    merged = Image.alpha_composite(base.convert("RGBA"), overlay).convert("RGB")
    return draw_labeled_copy(merged, f"{label} / normalized grid")


def write_image(image: Image.Image, path: Path, force: bool) -> None:
    if path.exists() and not force:
        raise FileExistsError(
            f"Review image already exists: {path}; use --force to replace it"
        )
    image.save(path, format="PNG", optimize=True)


def main() -> int:
    args = parse_args()
    if args.review_height < 200:
        raise SystemExit("--review-height must be at least 200")

    args.out_dir.mkdir(parents=True, exist_ok=True)
    strict_failures: list[str] = []
    summaries: list[str] = []

    for raw_label, source_name, render_name in args.pair:
        label = safe_label(raw_label)
        source_path = Path(source_name)
        render_path = Path(render_name)
        source = load_rgb(source_path)
        render = load_rgb(render_path)

        source_ratio = source.width / source.height
        render_ratio = render.width / render.height
        ratio_delta = abs(source_ratio - render_ratio) / source_ratio
        if ratio_delta > 0.01:
            message = (
                f"{label}: aspect-ratio difference {ratio_delta:.2%} "
                f"(source {source.width}x{source.height}, "
                f"render {render.width}x{render.height})"
            )
            print(f"WARNING: {message}", file=sys.stderr)
            if args.strict:
                strict_failures.append(message)

        write_image(
            make_comparison(source, render, label, args.review_height),
            args.out_dir / f"{label}-compare.png",
            args.force,
        )
        write_image(
            make_overlay(source, render),
            args.out_dir / f"{label}-overlay.png",
            args.force,
        )
        write_image(
            make_grid(source, label),
            args.out_dir / f"{label}-source-grid.png",
            args.force,
        )
        write_image(
            make_grid(render, label),
            args.out_dir / f"{label}-render-grid.png",
            args.force,
        )
        summaries.append(
            f"{label}: source {source.width}x{source.height}, "
            f"render {render.width}x{render.height}, "
            f"aspect delta {ratio_delta:.2%}"
        )

    print("\n".join(summaries))
    if strict_failures:
        print(
            "Strict review failed because source and render aspect ratios do not match.",
            file=sys.stderr,
        )
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
