"""Public interface specification for dual-stage YOLO + Champion Classifier vision.

NOTE: Proprietary TensorRT/ONNX inference engines, coordinate projections, OOD gates,
and trained weights are intentionally omitted from this public showcase repository.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Tuple

from jcc.layout import Layout


@dataclass
class YoloDetectionResult:
    """Structured output contract of the dual-stage visual detector."""

    board_stars: Dict[Tuple[int, int], int] = field(default_factory=dict)
    bench_stars: Dict[int, int] = field(default_factory=dict)
    board_heroes: Dict[Tuple[int, int], Tuple[str, float, int]] = field(default_factory=dict)
    bench_heroes: Dict[int, Tuple[str, float, int]] = field(default_factory=dict)
    orb_points: List[Tuple[float, float]] = field(default_factory=list)
    anvil_slots: List[int] = field(default_factory=list)


class YoloVision:
    """Abstract dual-stage object detection + champion classification contract."""

    ready: bool = False
    backend_label: str = "private"

    def __init__(self, layout: Layout) -> None:
        self.layout = layout

    def detect(self, img: Any, conf_thr: float = 0.45, shop_open: bool = False) -> YoloDetectionResult:
        """Run Stage-1 detection + Stage-2 batched champion classification."""
        raise NotImplementedError("Private module — not distributed in public showcase.")
