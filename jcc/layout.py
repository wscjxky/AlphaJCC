"""Public interface specification for normalized screen/grid layout mapping.

NOTE: Proprietary coordinate geometry and multi-device calibration implementations
are intentionally omitted from this public showcase repository.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Optional, Tuple


class Layout:
    """Abstract layout geometry contract for 4x7 board, 9-slot bench, and 5-slot shop."""

    def __init__(self, config_path: Optional[Path] = None) -> None:
        self.config_path = config_path
        self.cfg: Dict[str, Any] = {}

    def board_cell_center(self, row: int, col: int) -> Tuple[float, float]:
        """Return normalized (rx, ry) center of board hex (row in 1..4, col in 1..7)."""
        raise NotImplementedError("Private module — not distributed in public showcase.")

    def bench_slot_center(self, slot: int) -> Tuple[float, float]:
        """Return normalized (rx, ry) center of bench slot (1..9)."""
        raise NotImplementedError("Private module — not distributed in public showcase.")

    def shop_slot_cfg(self, slot: int) -> Dict[str, Any]:
        """Return normalized ROI spec for shop card slot (1..5)."""
        raise NotImplementedError("Private module — not distributed in public showcase.")
