from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml


@dataclass(frozen=True)
class ModelConfig:
    base: str = "black-forest-labs/FLUX.1-Kontext-dev"
    adapter: Path | None = None
    dtype: str = "bfloat16"
    device: str = "cuda"


@dataclass(frozen=True)
class GenerationConfig:
    steps: int = 28
    guidance: float = 2.5
    seed: int = 42
    max_side: int = 1024


@dataclass(frozen=True)
class AppConfig:
    model: ModelConfig = field(default_factory=ModelConfig)
    generation: GenerationConfig = field(default_factory=GenerationConfig)


def _reject_unknown(section: str, raw: dict[str, Any], allowed: set[str]) -> None:
    extra = set(raw) - allowed
    if extra:
        raise ValueError(f"Unknown option(s) in {section}: {', '.join(sorted(extra))}")


def load_config(path: str | Path) -> AppConfig:
    """Load a strict YAML configuration without machine-specific defaults."""
    config_path = Path(path).expanduser().resolve()
    raw = yaml.safe_load(config_path.read_text(encoding="utf-8")) or {}
    _reject_unknown("root", raw, {"model", "generation"})
    model_raw = raw.get("model", {})
    generation_raw = raw.get("generation", {})
    _reject_unknown("model", model_raw, {"base", "adapter", "dtype", "device"})
    _reject_unknown("generation", generation_raw, {"steps", "guidance", "seed", "max_side"})
    if model_raw.get("adapter"):
        model_raw["adapter"] = Path(model_raw["adapter"]).expanduser()
    return AppConfig(
        model=ModelConfig(**model_raw),
        generation=GenerationConfig(**generation_raw),
    )

