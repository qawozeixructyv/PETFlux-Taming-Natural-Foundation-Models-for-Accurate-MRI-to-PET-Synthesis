from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageOps

KONTEXT_SIZES = (
    (672, 1568), (688, 1504), (720, 1456), (752, 1392), (800, 1328),
    (832, 1248), (880, 1184), (944, 1104), (1024, 1024), (1104, 944),
    (1184, 880), (1248, 832), (1328, 800), (1392, 752), (1456, 720),
    (1504, 688), (1568, 672),
)


def choose_canvas(width: int, height: int, *, max_side: int = 1024) -> tuple[int, int]:
    if min(width, height) <= 0:
        raise ValueError("Image dimensions must be positive")
    scale = max_side / 1024
    candidates = tuple(
        (max(64, round(w * scale / 16) * 16), max(64, round(h * scale / 16) * 16))
        for w, h in KONTEXT_SIZES
    )
    ratio = width / height
    return min(candidates, key=lambda size: abs(size[0] / size[1] - ratio))


def contain_on_canvas(
    image: Image.Image,
    canvas: tuple[int, int],
    *,
    fill: int | tuple[int, int, int] = 0,
) -> tuple[Image.Image, tuple[int, int, int, int]]:
    """Resize without distortion and center-pad; also return the content bounds."""
    fitted = ImageOps.contain(image.convert("RGB"), canvas, Image.Resampling.LANCZOS)
    left = (canvas[0] - fitted.width) // 2
    top = (canvas[1] - fitted.height) // 2
    output = Image.new("RGB", canvas, fill)
    output.paste(fitted, (left, top))
    return output, (left, top, left + fitted.width, top + fitted.height)


def open_prepared(path: str | Path, *, max_side: int = 1024) -> Image.Image:
    with Image.open(path) as image:
        prepared, _ = contain_on_canvas(
            image, choose_canvas(image.width, image.height, max_side=max_side)
        )
    return prepared

