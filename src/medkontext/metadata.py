from __future__ import annotations

from dataclasses import dataclass

from .manifest import PairRecord


@dataclass(frozen=True)
class MetadataPrompt:
    """Convert optional covariates to explicit, auditable prompt text."""

    prefix: str = "Create the corresponding PET image from this MRI."

    def render(self, record: PairRecord) -> str:
        details: list[str] = []
        if record.age is not None:
            details.append(f"age {record.age:g}")
        if record.sex:
            details.append(f"sex {record.sex.strip()}")
        if record.diagnosis:
            details.append(f"diagnosis {record.diagnosis.strip()}")
        base = record.prompt or self.prefix
        return f"{base} Clinical context: {', '.join(details)}." if details else base

