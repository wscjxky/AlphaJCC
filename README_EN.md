# AlphaJCC — Pure-Vision Autonomous Auto-Battler AI Architecture Showcase

**English** | [简体中文](README.md)

<p align="center">
  <img src="docs/emerald_ranked_showcase.jpg" width="460" alt="AlphaJCC Emerald IV Autonomous Ranked Showcase" />
</p>
<p align="center">
  <sub>Live Ranked Milestone: 100% local pure-vision autonomous AI climbing to <b>Emerald IV</b> (triple 3★ core 6-Guardian comp, MVP 3★ Jax with 120,680 damage)</sub>
</p>

<p align="center">
  <img src="docs/04_4-3_artifact_anvil.jpg" width="760" alt="Live Debug — YOLO11n Star & Artifact Anvil Detection" />
</p>
<p align="center">
  <sub>Live Vision Debug: real-time YOLO11n detection of board/bench 1★/2★ units and bench artifact anvils (<code>anvil 0.93</code>)</sub>
</p>

> **Scope & Copyright Notice (All Rights Reserved)**  
> This repository serves strictly as a **system architecture showcase, data contract specification, and interface-only SDK**.  
> All proprietary runtime implementations—including frame capture & input drivers, OCR/CV parsers, dual-stage model weights and training pipelines, calibrated UI coordinates, state reconciliation logic, ranked strategy playbooks, and remote telemetry consoles—are **private and intentionally omitted**. No license is granted for redistribution or commercial use without explicit written permission from the author.

---

## Overview

**AlphaJCC** is a 100% local, pure-vision autonomous decision-making architecture designed for Set 19 auto-battler environments. Operating purely from external visual frames through clean abstraction boundaries—**no memory reading, no process injection, and zero external LLM API dependencies**—it achieves millisecond-level dual-stage visual perception, structured state modeling, and multi-line strategic planning on a single consumer GPU (e.g., RTX 3080 Ti).

---

## System Architecture

```mermaid
flowchart LR
    Frame["Normalized Screen Frame\n(External Vision Only)"] --> Perc["Hybrid Perception Interface\nPerception (OCR + Atlas Matching)"]
    Frame --> Y1["Stage-1 Object Detector\nTensorRT FP16 (~2ms)\nStars / Orbs / Anvils"]
    Y1 --> Y2["Stage-2 Champion Classifier\nTensorRT FP16 (~2ms)\nBatched ID + Open-Set Gate"]
    Perc --> State["Event-Driven StateTracker\n+ Matchmaking Pool Tracker"]
    Y1 --> State
    Y2 --> State
    State --> Policy["Pluggable Policy Interface\nPolicy (<1ms)\nTempo / Augments / Items / Positioning"]
    Policy --> Plan["Standardized Action Plan\nRoundPlan"]
```

---

## Architectural Highlights

1. **Dual-Stage Native TensorRT FP16 Vision (~24 ms End-to-End)**
   - **Stage-1 Detector**: Real-time localization of 1★/2★/3★ star badges, loot orbs, and bench item anvils (`mAP50 = 0.9904` on validation set).
   - **Stage-2 Batched Champion Classifier**: Single-batch GPU inference with dual confidence + top1-top2 margin open-set gating to prevent closed-set misclassification on unseen units.
   - **Hybrid HUD & Item Recognition**: Cropped local OCR cross-checked against per-level XP curves plus normalized equipment atlas matching.

2. **Event-Driven State Modeling & Self-Healing**
   - Tracks board, bench, star merges, item inventories, and serializable checkpoints with multi-frame consistency checks to filter transient animation or VFX noise.

3. **Sub-Millisecond Strategic Policy & Mirror Positioning**
   - Clean `Policy.decide(GameState) -> RoundPlan` contract supporting multi-line comp routing (reroll vs. fast-8/9 tempo), keep-best augment rerolling, anti-duplicate role-based item crafting, and 180° late-game mirror positioning.

---

## Live Vision & Champion Classifier Showcase

<p align="center">
  <img src="docs/00_all_6_overview.jpg" width="840" alt="YOLO11n 6-Scene Live Detection Overview" />
</p>
<p align="center">
  <sub>Stage-1 YOLO11n 6-scene live detection: 3★ core badges, loot orbs (<code>orb</code>), item anvils (<code>anvil</code>), and 9/9 bench under open shop</sub>
</p>

<p align="center">
  <img src="docs/all_hero_v2_qa_montage.jpg" width="840" alt="Stage-2 Champion Classifier QA Montage" />
</p>
<p align="center">
  <sub>Stage-2 real-match champion crop QA contact sheet (passive self-harvesting + visual quality audit)</sub>
</p>

---

## Measured Local Benchmarks (RTX 3080 Ti)

| Module | Backend | Measured Metric | Latency |
| :--- | :--- | :--- | :--- |
| Stage-1 Object Detection | TensorRT FP16 | `mAP50 = 0.9904` | ~2 ms |
| Stage-2 Champion Classification | TensorRT FP16 (Batched) | Core roster Top-1 `>99%` | ~2 ms |
| Dual-Stage Vision E2E | Stage-1 + Stage-2 | Zero-click stars / heroes / orbs / anvils | ~24 ms |
| Equipment Atlas Matching | Normalized template matching | Components / BiS / Radiant / Artifacts / Tools | ~8 ms |
| Macro Policy & Mirror Planner | Local deterministic engine | Econ / augments / items / positioning | < 1 ms |

---

## Repository Structure (Public Interface Layer)

```text
AlphaJCC/
├── configs/
│   └── layout.example.yaml     # Placeholder normalized layout schema (no real coordinates)
├── jcc/
│   ├── state.py                # Standardized GameState / UnitInstance / ActionStep / RoundPlan schemas
│   ├── layout.py               # Normalized grid/UI layout contract (interface stub)
│   ├── perception.py           # Hybrid OCR/CV perception contract (interface stub)
│   ├── yolo_vision.py          # Dual-stage detection/classification contract (interface stub)
│   ├── item_vision.py          # Equipment icon matcher contract (interface stub)
│   ├── state_tracker.py        # Event-driven state machine contract (interface stub)
│   ├── scout_positioning.py    # Matchmaking & mirror positioning contract (interface stub)
│   └── policy/
│       └── base.py             # Abstract Policy interface: decide(GameState) -> RoundPlan
├── README.md                   # Chinese documentation
├── README_EN.md                # English documentation (this file)
└── requirements.txt            # Minimal Python dependency list
```

---

## Disclaimer

This repository is intended strictly for **computer vision, state modeling, planning, and reinforcement learning research**. Do not use it in violation of any game's fair-play policy or terms of service. For academic discussion, please open a GitHub Issue.
