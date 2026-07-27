from __future__ import annotations

from pathlib import Path

import torch
from PIL import Image
from tqdm import tqdm

from .config import AppConfig
from .imaging import open_prepared
from .manifest import read_manifest
from .metadata import MetadataPrompt

_DTYPES = {"float16": torch.float16, "bfloat16": torch.bfloat16, "float32": torch.float32}


class TranslationRunner:
    def __init__(self, config: AppConfig) -> None:
        self.config = config
        self._pipeline = None

    def _load(self):
        if self._pipeline is not None:
            return self._pipeline
        from diffusers import FluxKontextPipeline

        dtype = _DTYPES.get(self.config.model.dtype)
        if dtype is None:
            raise ValueError(f"Unsupported dtype: {self.config.model.dtype}")
        pipe = FluxKontextPipeline.from_pretrained(self.config.model.base, torch_dtype=dtype)
        if self.config.model.adapter:
            pipe.load_lora_weights(str(self.config.model.adapter))
        self._pipeline = pipe.to(self.config.model.device)
        return self._pipeline

    def translate(self, image: Image.Image, prompt: str, seed: int) -> Image.Image:
        generator = torch.Generator(device=self.config.model.device).manual_seed(seed)
        return self._load()(
            image=image,
            prompt=prompt,
            num_inference_steps=self.config.generation.steps,
            guidance_scale=self.config.generation.guidance,
            generator=generator,
        ).images[0]

    def run_manifest(self, manifest: str | Path, output: str | Path) -> int:
        destination = Path(output).expanduser().resolve()
        destination.mkdir(parents=True, exist_ok=True)
        records = list(read_manifest(manifest))
        prompt_builder = MetadataPrompt()
        for index, record in enumerate(tqdm(records, desc="Translating")):
            image = open_prepared(record.source, max_side=self.config.generation.max_side)
            generated = self.translate(
                image, prompt_builder.render(record), self.config.generation.seed + index
            )
            generated.save(destination / f"{index:05d}_{record.source.stem}.png")
        return len(records)

