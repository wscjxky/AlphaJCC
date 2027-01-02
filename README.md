# AlphaJCC — 纯视觉端到端金铲铲之战 / 云顶之弈自主 AI 架构展示 【新增站位自动调整，模拟战斗胜率，推荐亚索永恩，可网页监控实战】

[English](README_EN.md) | **简体中文**

<p align="center">
  <img src="docs/emerald_ranked_showcase.jpg" width="460" alt="AlphaJCC 全自动排位打上流光翡翠 IV 实绩" />
</p>
<p align="center">
  <sub>实盘战绩展示：100% 本地纯视觉 AI 全自动排位已打上 <b>流光翡翠 IV</b>（三核心 3★ 满装 6 护卫，单局贾克斯输出 120,680 全场最佳）</sub>
</p>

<p align="center">
  <img src="docs/04_4-3_artifact_anvil.jpg" width="760" alt="实战图Debug — YOLO11n 实时检测星级与神器锻造器" />
</p>
<p align="center">
  <sub>实战视觉 Debug：实时框选场上/备战席 1★/2★ 星级与备战席神器锻造器（<code>anvil 0.93</code>）</sub>
</p>

> **开源范围与版权声明（All Rights Reserved）**  
> 本仓库仅作为 **系统架构说明、数据契约（Schemas）与核心模块抽象接口规范（Interface-Only Showcase）** 公开展示。  
> 涉及真实画面采集与触控驱动、OCR/视觉识别具体实现、双阶段模型权重与训练脚本、屏幕坐标标定、完整状态机对账、实时策略大脑及远程操控模块均为**闭源私有实现**，不在本仓库分发。未经作者明确书面许可，禁止对本仓库任何内容进行商业使用或二次分发。

---

## 项目简介

**AlphaJCC** 是一套 100% 本地运行、纯视觉驱动的自走棋（Set 19）端到端自主决策架构。系统仅通过外部视觉观测与抽象动作接口运行——**不读取游戏内存、不注入进程、零云端大模型 API 依赖**，在单张消费级 GPU（如 RTX 3080 Ti）上即可实现毫秒级双阶段视觉感知、状态建模与多阵容博弈决策。

---

## 系统架构

```mermaid
flowchart LR
    Frame["归一化屏幕帧输入\n(纯外部视觉)"] --> Perc["混合感知接口\nPerception (OCR + 模板匹配)"]
    Frame --> Y1["一阶段目标检测\nTensorRT FP16 (~2ms)\n星级 / 法球 / 锻造器"]
    Y1 --> Y2["二阶段英雄分类\nTensorRT FP16 (~2ms)\n批量全英雄识别 + 开集拒识"]
    Perc --> State["事件驱动状态机\nStateTracker + 对手池追踪"]
    Y1 --> State
    Y2 --> State
    State --> Policy["可插拔战略大脑\nPolicy Interface (<1ms)\n节奏 / 刷牌 / 海克斯 / 装备 / 对位"]
    Policy --> Plan["标准化动作计划\nRoundPlan"]
```

---

## 核心设计亮点

1. **双阶段原生 TensorRT FP16 视觉感知（端到端 ~24 ms）**
   - **一阶段目标检测**：实时检出棋盘/备战席星级徽章（1★/2★/3★）、战利品法球与锻造器（验证集 `mAP50 = 0.9904`）。
   - **二阶段全英雄批量分类**：单批并发分类并结合置信度与 Top1-Top2 边际双门限护栏，消除闭集 Softmax 误判，未知/低置信目标自动降级定向复核。
   - **混合 HUD 与装备识别**：局部裁剪 OCR + 等级经验上限交叉校验 + 官方装备图集匹配。

2. **事件驱动状态机与容错自愈**
   - 维护棋盘、备战席、星级合成、装备栏与断点快照，内置物理防误操作校验与多帧一致性复核，降低单帧动画/特效抖动对状态账本的干扰。

3. **毫秒级多阵容策略与后期镜像对位**
   - 标准化 `Policy.decide(GameState) -> RoundPlan` 抽象接口，支持低费赌狗与高费速 8/9 运营双线切换、海克斯“留最优”博弈刷新、分职业防重装合成以及基于对手匹配冷却窗口的 180° 镜像站位规划。

---

## 实盘视觉检测与英雄图鉴展示

<p align="center">
  <img src="docs/00_all_6_overview.jpg" width="840" alt="YOLO11n 六场景实盘检测总览" />
</p>
<p align="center">
  <sub>一阶段 YOLO11n 实盘六场景检出效果：三核 3★ 徽章、战利品蓝/金法球（<code>orb</code>）、锻造器（<code>anvil</code>）及满格备战席</sub>
</p>

<p align="center">
  <img src="docs/all_hero_v2_qa_montage.jpg" width="840" alt="二阶段全英雄分类器真实图鉴抽检" />
</p>
<p align="center">
  <sub>二阶段全英雄分类器真实对局采集图鉴抽检（自动静默采集 + 人工质检拼图）</sub>
</p>

---

## 实测基准（RTX 3080 Ti 本地推理）

| 模块 | 实现形态 | 实测指标 | 延迟 |
| :--- | :--- | :--- | :--- |
| 一阶段目标检测 | TensorRT FP16 | `mAP50 = 0.9904` | ~2 ms |
| 二阶段英雄分类 | TensorRT FP16（Batch 推理） | 核心英雄 Top-1 `>99%` | ~2 ms |
| 双阶段端到端视觉 | Stage-1 + Stage-2 | 零点击识星级/英雄/法球/锻造器 | ~24 ms |
| 装备栏图集匹配 | 归一化模板匹配 | 区分基础散件/成装/光明/神器/工具 | ~8 ms |
| 宏观策略 + 对位规划 | 本地确定性引擎 | 经济/海克斯/装备/镜像对位 | < 1 ms |

---

## 仓库目录结构（公开接口层）

```text
AlphaJCC/
├── configs/
│   └── layout.example.yaml     # 脱敏归一化布局 Schema 示例（无真实坐标）
├── jcc/
│   ├── state.py                # 标准化 GameState / UnitInstance / ActionStep / RoundPlan 数据契约
│   ├── layout.py               # 布局坐标几何抽象接口（Stub）
│   ├── perception.py           # 混合视觉感知抽象接口（Stub）
│   ├── yolo_vision.py          # 双阶段视觉检测/分类抽象接口（Stub）
│   ├── item_vision.py          # 装备图标识别抽象接口（Stub）
│   ├── state_tracker.py        # 事件状态机与断点恢复抽象接口（Stub）
│   ├── scout_positioning.py    # 对手池追踪与镜像对位抽象接口（Stub）
│   └── policy/
│       └── base.py             # 策略抽象基类 Policy.decide(GameState) -> RoundPlan
├── README.md                   # 中文架构文档
├── README_EN.md                # 英文架构文档
└── requirements.txt            # 基础 Python 依赖清单
```

---

## 免责声明

本项目仅用于 **计算机视觉、状态建模、博弈规划与强化学习** 方向的技术研究与个人架构展示，请勿用于任何违反游戏公平性或服务条款的场景。如有学术或技术交流需求，欢迎通过 GitHub Issues 联系。

兴趣交流
vx
wscjxkz
