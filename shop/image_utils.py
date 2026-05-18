from __future__ import annotations

import hashlib
import math
from io import BytesIO
from pathlib import PurePosixPath

from django.core.files.base import ContentFile
from PIL import Image, ImageOps, UnidentifiedImageError


THUMBNAIL_QUALITY = 76


def parse_size(size: str | tuple[int, int]) -> tuple[int, int]:
    if isinstance(size, tuple):
        return size

    width, height = size.lower().split("x", 1)
    return int(width), int(height)


def get_thumbnail_url(image_field, size: str | tuple[int, int], quality: int = THUMBNAIL_QUALITY) -> str:
    if not image_field:
        return ""

    try:
        width, height = parse_size(size)
    except (AttributeError, TypeError, ValueError):
        return image_field.url

    try:
        thumbnail_name = _thumbnail_name(image_field, width, height)
        storage = image_field.storage

        if not storage.exists(thumbnail_name):
            _create_thumbnail(image_field, thumbnail_name, width, height, quality)

        return storage.url(thumbnail_name)
    except Exception:
        return image_field.url


def _thumbnail_name(image_field, width: int, height: int) -> str:
    source_name = image_field.name
    source_path = PurePosixPath(source_name)
    source_size = _safe_source_size(image_field)
    signature = hashlib.md5(f"{source_name}:{source_size}".encode("utf-8")).hexdigest()[:10]
    base_name = source_path.with_suffix("").as_posix()

    return f"cache/images/{base_name}_{width}x{height}_{signature}.webp"


def _safe_source_size(image_field) -> int:
    try:
        return image_field.storage.size(image_field.name)
    except Exception:
        return 0


def _create_thumbnail(image_field, thumbnail_name: str, width: int, height: int, quality: int) -> None:
    storage = image_field.storage

    with storage.open(image_field.name, "rb") as source:
        try:
            image = Image.open(source)
            image = ImageOps.exif_transpose(image)
            image.load()
        except (OSError, UnidentifiedImageError):
            return

    image = _resize_cover(image, width, height)
    if image.mode not in ("RGB", "RGBA"):
        image = image.convert("RGBA" if "A" in image.getbands() else "RGB")

    output = BytesIO()
    image.save(output, format="WEBP", quality=quality, method=6)
    if storage.exists(thumbnail_name):
        return

    saved_name = storage.save(thumbnail_name, ContentFile(output.getvalue()))
    if saved_name != thumbnail_name and storage.exists(thumbnail_name):
        storage.delete(saved_name)


def _resize_cover(image: Image.Image, width: int, height: int) -> Image.Image:
    source_width, source_height = image.size
    if source_width <= 0 or source_height <= 0:
        return image

    ratio = max(width / source_width, height / source_height)
    resized_width = max(width, math.ceil(source_width * ratio))
    resized_height = max(height, math.ceil(source_height * ratio))
    resized = image.resize((resized_width, resized_height), Image.Resampling.LANCZOS)

    left = max(0, (resized_width - width) // 2)
    top = max(0, (resized_height - height) // 2)
    return resized.crop((left, top, left + width, top + height))
