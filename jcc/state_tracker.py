"""Public interface specification for event-driven match state tracking.

NOTE: Proprietary reconciliation rules, star-merge tracking, ghost pruning, and
checkpoint recovery logic are intentionally omitted from this public showcase repository.
"""
from __future__ import annotations

from typing import Any, Dict, List, Tuple

from jcc.state import GameState, UnitInstance


class StateTracker:
    """Abstract event-driven board/bench/star state machine contract."""

    def __init__(self, catalog: Any = None) -> None:
        self.catalog = catalog
        self.board: Dict[Tuple[int, int], UnitInstance] = {}
        self.bench: Dict[int, UnitInstance] = {}

    def reset(self) -> None:
        """Reset all per-match state for a fresh game."""
        raise NotImplementedError("Private module — not distributed in public showcase.")

    def all_units(self) -> List[UnitInstance]:
        """Return all currently tracked board and bench units."""
        return list(self.board.values()) + list(self.bench.values())

    def reconcile_prep(self, obs: GameState) -> GameState:
        """Fuse visual observations with internal ledger during preparation."""
        raise NotImplementedError("Private module — not distributed in public showcase.")

    def to_checkpoint(self) -> Dict[str, Any]:
        """Serialize current match state to a hot-restart checkpoint dict."""
        raise NotImplementedError("Private module — not distributed in public showcase.")

    def load_checkpoint(self, data: Dict[str, Any]) -> None:
        """Restore match state from a serialized checkpoint dict."""
        raise NotImplementedError("Private module — not distributed in public showcase.")
