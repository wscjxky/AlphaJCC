"""Structured, serializable GameState & RoundPlan schemas for JCC."""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any, Dict, List, Optional, Tuple


@dataclass
class ShopCard:
    slot: int               # 1..5 (left to right)
    name: str               # Chinese champion name (e.g., "盖伦")
    cost: int               # 1..5 (0 if unknown)
    bought: bool = False
    confidence: float = 1.0


@dataclass
class UnitInstance:
    uid: int
    name: str
    cost: int = 0
    star: int = 1           # 1, 2, 3
    area: str = "bench"     # "bench" | "board"
    slot: int = 0           # 1..9 when area == "bench"
    row: int = 0            # 1..4 when area == "board" (1 = backline/bottom, 4 = frontline/top)
    col: int = 0            # 1..7 when area == "board"
    items: List[str] = field(default_factory=list)
    pending_component: str = ""  # Non-empty if a single loose base component landed and needs 1-drag completion!


@dataclass
class GameState:
    stage: str = ""                 # e.g., "1-3", "2-1"
    phase: str = "unknown"          # "prep" | "combat" | "carousel" | "augment" | "ended"
    round_time: int = 0
    gold: int = 0
    level: int = 1
    xp_cur: int = 0
    xp_max: int = 0
    hp: Optional[int] = None        # None when occluded by shop overlay (tracker preserves last_known_hp!)
    board_cap: int = 1
    shop_open: bool = True
    shop: List[ShopCard] = field(default_factory=list)
    bench: List[UnitInstance] = field(default_factory=list)
    board: List[UnitInstance] = field(default_factory=list)
    bench_occupied: List[int] = field(default_factory=list)
    board_occupied: List[str] = field(default_factory=list)
    traits_text: List[str] = field(default_factory=list)
    augment_choices: List[str] = field(default_factory=list)
    item_count: int = 0             # yellow badge count on left equipment drawer
    items_bag: List[str] = field(default_factory=list)          # recognized item names in slots 1..N
    loot_orbs: List[Tuple[float, float]] = field(default_factory=list)  # normalized (rx, ry) of dropped orbs
    timestamp: float = 0.0

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass
class ActionStep:
    kind: str                       # "buy" | "sell_bench" | "sell_board" | "deploy" | "bench" | "move" | "refresh" | "buy_xp" | "equip" | "choose_augment"
    params: Dict[str, Any] = field(default_factory=dict)
    reason: str = ""


@dataclass
class RoundPlan:
    actions: List[ActionStep] = field(default_factory=list)
    strategy_note: str = ""

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)
