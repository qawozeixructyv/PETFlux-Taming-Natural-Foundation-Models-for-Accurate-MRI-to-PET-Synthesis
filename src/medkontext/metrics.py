from __future__ import annotations

import math

import numpy as np
from PIL import Image


def _normalized_rgb(image: Image.Image) -> np.ndarray:
    return np.asarray(image.convert("RGB"), dtype=np.float32) / 255.0


def psnr(prediction: Image.Image, target: Image.Image) -> float:
    pred = _normalized_rgb(prediction)
    truth = _normalized_rgb(target.resize(prediction.size, Image.Resampling.LANCZOS))
    mse = float(np.mean((pred - truth) ** 2))
    return math.inf if mse == 0 else -10.0 * math.log10(mse)


def ssim(prediction: Image.Image, target: Image.Image) -> float:
    from skimage.metrics import structural_similarity

    pred = _normalized_rgb(prediction)
    truth = _normalized_rgb(target.resize(prediction.size, Image.Resampling.LANCZOS))
    return float(structural_similarity(pred, truth, channel_axis=2, data_range=1.0))

