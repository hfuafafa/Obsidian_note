---
id: KB-SPEC-006
title: 哪些型号支持 Alexa、最低固件版本是多少
category: 13-规格参数速查
audience: [B端客户]
severity: 普通
status: 待核实
evidence_level: B
evidence:
  - 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk218
models: [B3, B4, 8330-W, K8028-3WS, K8208-W, K8508-W, G4H-2, G4S-3]
firmware: any
updated: 2026-12-07
tags: [Alexa, 语音助手, 固件版本]
---

# 哪些型号支持 Alexa、最低固件版本是多少

> 可先按以下表格回答：B4 系列、8330-W、G4H-2/K8508-W（含涂鸦版）支持 Alexa；常电摄像机需固件 ≥3.5.7.0，K8028-3WS 需 ≥3.1.8.0，G4S-3 需 ≥3.1.6.0，有线 NVR/POE NVR 需 ≥3.2.0.0；B3 系列和电池机型不支持。K8208-W 一行原文自相矛盾，待核实。

## 适用范围

- 型号：见下表
- 固件：见下表「最低版本」列

## 现象

- 用户询问某型号能否接入 Amazon Alexa 智能音箱，或固件版本不够无法使用。

## B端客户：排查与根因

- 支持情况（来源：Camera_FAQ_Knowledge_Base.md#chunk218）：

| 设备 | 最低版本 | 备注 |
|------|---------|------|
| B3 系列 | 不支持 | — |
| B4 系列 | 支持 | — |
| 8330-W | 支持 | — |
| 常电摄像机 | ≥3.5.7.0 | — |
| WNVR（K8028-3WS） | ≥3.1.8.0 | — |
| K8208-W | 3.2.0.2 | 不支持（安凯电池测试版） |
| G4H-2 / K8508-W | 所有版本 | 包括涂鸦（Graffiti）版本 |
| G4S-3 | ≥3.1.6.0 | — |
| 有线 NVR / POE NVR | ≥3.2.0.0 | — |
| 电池摄像机 | 不兼容 | — |

- 说明：Alexa 授权用于接入 Amazon 智能音箱（来源：Camera_FAQ_Knowledge_Base.md#chunk218）。
- 原文表述不清，待核实：K8208-W 一行同时写了「最低版本 3.2.0.2」和「不支持（安凯电池测试版）」，两种说法矛盾，需确认该型号到底支持与否。
- 需向 FAE 提供：具体型号、当前固件版本、APP 中 Alexa 绑定页面截图。

## 来源与证据

| 事实 | 来源 | 等级 |
|------|------|------|
| 各型号 Alexa 支持情况与最低固件版本（见上表） | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk218` | B |
| K8208-W 行同时写「3.2.0.2」与「不支持」，原文自相矛盾，待核实 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk218` | B |

## 变更记录

| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库翻译重组 | `Camera_FAQ_Knowledge_Base.md#chunk218` | 编写专家 / 待终审 |
