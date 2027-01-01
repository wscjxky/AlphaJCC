"""Public interface specification for equipment icon recognition.

NOTE: Proprietary template atlases, color-variant matching, and similarity scoring
are intentionally omitted from this public showcase repository.
"""
from __future__ import annotations

from typing import Any, List, Tuple


class ItemIconRecognizer:
    """Abstract item icon matcher contract."""

    def recognize_slot(self, crop: Any) -> Tuple[str, float]:
        """Match an equipment slot crop against the item atlas."""
        raise NotImplementedError("Private module — not distributed in public showcase.")

    def recognize_bag(self, img: Any) -> List[str]:
        """Recognize all visible items in the equipment drawer."""
        raise NotImplementedError("Private module — not distributed in public showcase.")
