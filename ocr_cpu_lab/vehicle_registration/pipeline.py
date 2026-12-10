"""Multi-page vehicle registration certificate OCR interface."""
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Sequence

@dataclass
class RegistrationOCR:
    """Recognize key fields from all pages of one registration certificate."""
    config_path: str | Path = "configs/scenes/vehicle_registration.yaml"

    def recognize(self, images: Sequence[str | Path]) -> dict[str, Any]:
        """Return document-level output with page provenance and review status."""
        if not images:
            raise ValueError("images must contain at least one page")
        raise NotImplementedError("OCR and extraction backends are not integrated yet.")
