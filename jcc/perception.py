"""Public interface specification for hybrid OCR + OpenCV perception.

NOTE: Proprietary ROI parsers, OCR heuristics, loot-orb detectors, and equipped-item
visual counters are intentionally omitted from this public showcase repository.
"""
from __future__ import annotations

from typing import Any, List, Optional, Tuple

from jcc.layout import Layout
from jcc.state import GameState


class Perception:
    """Abstract hybrid perception interface converting raw frames into GameState."""

    def __init__(self, layout: Layout, catalog: Any = None) -> None:
        self.layout = layout
        self.catalog = catalog

    def warmup(self) -> None:
        """Warm up OCR / vision backends."""
        raise NotImplementedError("Private module — not distributed in public showcase.")

    def parse_frame(self, img: Any, include_board: bool = False) -> GameState:
        """Parse a full game frame into a structured GameState."""
        raise NotImplementedError("Private module — not distributed in public showcase.")

    def parse_shop_fast(self, img: Any, need_level: bool = False) -> GameState:
        """Low-latency shop/gold/HUD parse for fast roll loops."""
        raise NotImplementedError("Private module — not distributed in public showcase.")

    def parse_equip_drawer_items(self, img: Any, expected_count: Optional[int] = None) -> List[str]:
        """Recognize items present in the equipment inventory."""
        raise NotImplementedError("Private module — not distributed in public showcase.")

    def detect_loot_orbs(self, img: Any) -> List[Tuple[float, float]]:
        """Detect normalized coordinates of collectible loot orbs on the arena."""
        raise NotImplementedError("Private module — not distributed in public showcase.")

    def count_board_unit_items_visual(self, img: Any, row: int, col: int) -> Optional[int]:
        """Visually count equipped items beneath an allied unit's health bar."""
        raise NotImplementedError("Private module — not distributed in public showcase.")
