from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Iterator


@dataclass(frozen=True)
class PairRecord:
    source: Path
    target: Path | None
    prompt: str
    subject_id: str | None = None
    age: float | None = None
    sex: str | None = None
    diagnosis: str | None = None


def _optional_path(value: str | None, base: Path) -> Path | None:
    if not value:
        return None
    path = Path(value)
    return path if path.is_absolute() else (base / path).resolve()


def read_manifest(path: str | Path, *, require_targets: bool = False) -> Iterator[PairRecord]:
    """Yield records from a portable, UTF-8 CSV manifest."""
    manifest = Path(path).expanduser().resolve()
    with manifest.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        missing = {"source", "prompt"} - set(reader.fieldnames or ())
        if missing:
            raise ValueError(f"Manifest lacks columns: {', '.join(sorted(missing))}")
        for row_number, row in enumerate(reader, start=2):
            source = _optional_path(row.get("source"), manifest.parent)
            target = _optional_path(row.get("target"), manifest.parent)
            if source is None:
                raise ValueError(f"Row {row_number}: source is empty")
            if require_targets and target is None:
                raise ValueError(f"Row {row_number}: target is required")
            yield PairRecord(
                source=source,
                target=target,
                prompt=(row.get("prompt") or "").strip(),
                subject_id=(row.get("subject_id") or None),
                age=float(row["age"]) if row.get("age") else None,
                sex=(row.get("sex") or None),
                diagnosis=(row.get("diagnosis") or None),
            )

