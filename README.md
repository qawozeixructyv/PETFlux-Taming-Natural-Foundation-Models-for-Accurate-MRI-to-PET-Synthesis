# MedKontext

MedKontext is a configuration-driven toolkit for paired MRI-to-PET translation
with FLUX Kontext and optional LoRA adapters. It replaces machine-specific
experiment scripts with a portable Python package and one CLI.

> Research use only. Generated images are not medical advice and must not be used
> for diagnosis or treatment without independent clinical validation.

## Included

- strict YAML configuration without workstation paths;
- portable CSV manifests for paired images and optional clinical covariates;
- aspect-ratio-aware preprocessing;
- deterministic Diffusers inference;
- PSNR/SSIM helpers, tests, packaging, and privacy guidance.

Checkpoints, patient data, generated outputs, scheduler logs, and third-party model
weights are intentionally excluded.

## Install and run

```bash
python -m venv .venv
python -m pip install -e ".[metrics,dev]"
medkontext validate examples/manifest.csv --require-targets
medkontext infer --config configs/inference.example.yaml \
  --manifest examples/manifest.csv --output outputs/demo
```

Set `model.adapter` in YAML to a local LoRA directory when required. FLUX model
access remains subject to its provider's license. Authenticate through Hugging Face
tooling and never commit credentials.

## Data format

The CSV requires `source` and `prompt`; paths may be relative to the CSV:

```csv
source,target,prompt,subject_id,age,sex,diagnosis
images/mri.png,images/pet.png,Generate an AV45 PET image from this MRI.,case-001,72,F,CN
```

Do not publish original manifests: paths and identifiers can leak protected
information. Release only de-identified examples with redistribution permission.
The MIT license does not relicense ADNI or other data, weights, or models.

See [MIGRATION.md](MIGRATION.md) for the research-folder mapping.
