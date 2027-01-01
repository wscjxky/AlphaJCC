"""Base interface for all decision policies (rule-based, LLM teacher, or trained model)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional

from jcc.state import GameState, RoundPlan


class Policy(ABC):
    name: str = "base"

    @abstractmethod
    def decide(self, state: GameState, meta: Optional[Dict[str, Any]] = None) -> RoundPlan:
        """Given structured GameState (and optional patch/comp metadata), return a RoundPlan."""
        raise NotImplementedError
