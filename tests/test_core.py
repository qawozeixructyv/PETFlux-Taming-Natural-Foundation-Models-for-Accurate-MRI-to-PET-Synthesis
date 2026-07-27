from pathlib import Path

from PIL import Image

from medkontext.imaging import choose_canvas, contain_on_canvas
from medkontext.manifest import read_manifest


def test_canvas_preserves_landscape_orientation():
    width, height = choose_canvas(1600, 900)
    assert width > height
    assert width % 16 == height % 16 == 0


def test_padding_reports_content_box():
    output, bounds = contain_on_canvas(Image.new("RGB", (200, 100)), (300, 300))
    assert output.size == (300, 300)
    assert bounds == (0, 75, 300, 225)


def test_manifest_resolves_relative_paths(tmp_path: Path):
    manifest = tmp_path / "pairs.csv"
    manifest.write_text("source,prompt\nscan.png,translate\n", encoding="utf-8")
    assert next(read_manifest(manifest)).source == tmp_path / "scan.png"

