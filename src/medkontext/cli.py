from __future__ import annotations

import argparse
from pathlib import Path

from .config import load_config
from .inference import TranslationRunner
from .manifest import read_manifest


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="medkontext")
    commands = parser.add_subparsers(dest="command", required=True)
    validate = commands.add_parser("validate", help="validate a CSV manifest")
    validate.add_argument("manifest", type=Path)
    validate.add_argument("--require-targets", action="store_true")
    infer = commands.add_parser("infer", help="translate every record in a manifest")
    infer.add_argument("--config", type=Path, required=True)
    infer.add_argument("--manifest", type=Path, required=True)
    infer.add_argument("--output", type=Path, required=True)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    if args.command == "validate":
        count = sum(1 for _ in read_manifest(args.manifest, require_targets=args.require_targets))
        print(f"Manifest is valid: {count} record(s)")
        return 0
    count = TranslationRunner(load_config(args.config)).run_manifest(args.manifest, args.output)
    print(f"Wrote {count} image(s) to {args.output.resolve()}")
    return 0

