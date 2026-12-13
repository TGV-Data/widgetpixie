from __future__ import annotations

import argparse
import io
from dataclasses import dataclass
from pathlib import Path

from PIL import Image


THUMBNAIL_STEMS = ("thumbnail_1", "thumbnail_2", "thumbnail_3")
SOURCE_EXTENSIONS = (".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff")


@dataclass(frozen=True)
class ConversionResult:
    source: Path
    output: Path
    original_size: int
    webp_size: int
    quality: int
    target_size: int
    status: str


def normalize_image(image: Image.Image) -> Image.Image:
    has_alpha = image.mode in {"RGBA", "LA"} or (
        image.mode == "P" and "transparency" in image.info
    )
    if has_alpha:
        return image.convert("RGBA")
    if image.mode != "RGB":
        return image.convert("RGB")
    return image


def encode_webp(image: Image.Image, quality: int, method: int) -> bytes:
    buffer = io.BytesIO()
    image.save(buffer, "WEBP", quality=quality, method=method)
    return buffer.getvalue()


def best_webp_under_target(
    image: Image.Image,
    target_size: int,
    min_quality: int,
    max_quality: int,
    method: int,
) -> tuple[int, bytes]:
    max_quality_data = encode_webp(image, max_quality, method)
    if len(max_quality_data) <= target_size:
        return max_quality, max_quality_data

    best_quality = min_quality
    best_data = encode_webp(image, min_quality, method)
    if len(best_data) > target_size:
        return best_quality, best_data

    low = min_quality + 1
    high = max_quality - 1
    while low <= high:
        quality = (low + high) // 2
        data = encode_webp(image, quality, method)

        if len(data) <= target_size:
            best_quality = quality
            best_data = data
            low = quality + 1
        else:
            high = quality - 1

    if len(best_data) <= target_size:
        return best_quality, best_data

    return min_quality, best_data


def convert_one(
    source: Path,
    target_ratio: float,
    min_quality: int,
    max_quality: int,
    method: int,
    overwrite: bool,
) -> ConversionResult:
    output = source.with_suffix(".webp")
    original_size = source.stat().st_size
    target_size = max(1, int(original_size * target_ratio))

    if output.exists() and not overwrite:
        return ConversionResult(
            source=source,
            output=output,
            original_size=original_size,
            webp_size=output.stat().st_size,
            quality=-1,
            target_size=target_size,
            status="skipped",
        )

    with Image.open(source) as opened:
        image = normalize_image(opened)
        quality, data = best_webp_under_target(
            image=image,
            target_size=target_size,
            min_quality=min_quality,
            max_quality=max_quality,
            method=method,
        )

    output.write_bytes(data)
    webp_size = output.stat().st_size
    status = "converted" if webp_size <= target_size else "too_large"

    return ConversionResult(
        source=source,
        output=output,
        original_size=original_size,
        webp_size=webp_size,
        quality=quality,
        target_size=target_size,
        status=status,
    )


def find_thumbnail_sources(base_dir: Path, theme_pattern: str) -> list[Path]:
    sources: list[Path] = []
    for theme_dir in sorted(base_dir.glob(theme_pattern)):
        if not theme_dir.is_dir():
            continue

        for stem in THUMBNAIL_STEMS:
            for extension in SOURCE_EXTENSIONS:
                candidate = theme_dir / f"{stem}{extension}"
                if candidate.exists():
                    sources.append(candidate)
                    break

    return sources


def format_size(size: int) -> str:
    return f"{size / 1024:.1f} KB"


def print_result(result: ConversionResult, root: Path) -> None:
    try:
        relative_output = result.output.resolve().relative_to(root)
    except ValueError:
        relative_output = result.output
    if result.status == "skipped":
        print(f"SKIP  {relative_output} already exists")
        return

    saved_percent = 100 - (result.webp_size / result.original_size * 100)
    marker = "OK" if result.status == "converted" else "WARN"
    print(
        f"{marker}   {relative_output} "
        f"{format_size(result.original_size)} -> {format_size(result.webp_size)} "
        f"saved={saved_percent:.1f}% quality={result.quality}"
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Create WebP copies for thumbnail_1/2/3 inside control_center/theme_* "
            "and target files at or below 50% of the source size."
        )
    )
    parser.add_argument(
        "--base-dir",
        default="control_center",
        type=Path,
        help="Folder containing theme_* directories.",
    )
    parser.add_argument(
        "--theme-pattern",
        default="theme_*",
        help="Glob pattern for theme directories, for example theme_1 or theme_*.",
    )
    parser.add_argument(
        "--target-ratio",
        default=0.5,
        type=float,
        help="Maximum WebP size compared with the source file. 0.5 means 50%%.",
    )
    parser.add_argument("--min-quality", default=30, type=int)
    parser.add_argument("--max-quality", default=95, type=int)
    parser.add_argument(
        "--method",
        default=6,
        type=int,
        help="WebP compression effort, from 0 fastest to 6 smallest.",
    )
    parser.add_argument(
        "--overwrite",
        dest="overwrite",
        action="store_true",
        help="Replace existing .webp files. This is the default behavior.",
    )
    parser.add_argument(
        "--skip-existing",
        dest="overwrite",
        action="store_false",
        help="Keep existing .webp files and skip them.",
    )
    parser.set_defaults(overwrite=True)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = Path.cwd().resolve()
    base_dir = args.base_dir

    if not base_dir.exists():
        print(f"ERROR base directory not found: {base_dir}")
        return 1

    if not 0 < args.target_ratio < 1:
        print("ERROR --target-ratio must be between 0 and 1")
        return 1

    if not 0 <= args.min_quality <= args.max_quality <= 100:
        print("ERROR quality must satisfy 0 <= min_quality <= max_quality <= 100")
        return 1

    sources = find_thumbnail_sources(base_dir, args.theme_pattern)
    if not sources:
        print("No thumbnail_1/2/3 source files found.")
        return 1

    converted = 0
    skipped = 0
    warnings = 0

    for source in sources:
        result = convert_one(
            source=source,
            target_ratio=args.target_ratio,
            min_quality=args.min_quality,
            max_quality=args.max_quality,
            method=args.method,
            overwrite=args.overwrite,
        )
        print_result(result, root)

        if result.status == "converted":
            converted += 1
        elif result.status == "skipped":
            skipped += 1
        else:
            warnings += 1

    print(
        f"\nDone. converted={converted}, skipped={skipped}, "
        f"warnings={warnings}, total={len(sources)}"
    )
    return 0 if warnings == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main())
