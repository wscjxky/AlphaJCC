"""Public interface specification for opponent matchmaking & mirror positioning.

NOTE: Proprietary cooldown pool filtering, 180-degree board inversion, and
swap planners are intentionally omitted from this public showcase repository.
"""
from __future__ import annotations

from typing import Dict, List, Tuple

from jcc.state import UnitInstance


class MatchmakingTracker:
    """Abstract opponent-pool cooldown tracker contract."""

    def should_scout(self, stage: str) -> bool:
        """Return True when late-game scouting should be triggered."""
        raise NotImplementedError("Private module — not distributed in public showcase.")

    def get_candidate_opponents(self) -> List[str]:
        """Return narrowed next-round candidate opponents based on fight history."""
        raise NotImplementedError("Private module — not distributed in public showcase.")


def plan_comp_mirror_moves(
    board: Dict[Tuple[int, int], UnitInstance],
    enemy_carry_side: str,
    roles: Dict[str, List[str]],
) -> List[Tuple[Tuple[int, int], Tuple[int, int], str]]:
    """Compute minimal board swaps to mirror enemy carry positioning."""
    raise NotImplementedError("Private module — not distributed in public showcase.")
