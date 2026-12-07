---
id: KB-SET-006
title: 手机搜不到摄像机 WiFi 热点
category: 01-配网与添加设备
audience: [终端用户]
severity: 重要
status: 已核实
evidence_level: B
evidence:
  - 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk14
models: [通用]
firmware: any
updated: 2026-12-07
tags: [配网, WiFi, 热点, AP模式]
---

# 手机搜不到摄像机 WiFi 热点

> 可先按以下步骤排查：摄像机未配置前热点可被搜到，配置完成后热点会消失属正常；若确未配置仍搜不到，确认设备处于配网/热点模式后重启重试。

## 适用范围

- 型号：WiFi 摄像机（通用）
- 固件：不限
- 不适用：4G 设备

## 现象

手机 WiFi 列表中找不到摄像机发出的热点。

## 终端用户：先做什么

1. 确认摄像机尚未完成过配网：未配置前，手机可搜到设备热点；配置完成后设备热点会消失（设备由 AP 模式切换为 STA 模式），属正常现象（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk14）。
2. 若摄像机确实处于未配置状态仍搜不到热点，联系卖家/客服，并提供 <型号、固件版本、手机 WiFi 列表截图>。

## 来源与证据

| 事实 | 来源 | 等级 |
|------|------|------|
| 未配置前可搜到设备热点，配置完成后热点消失（AP 模式 → STA 模式） | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk14` | B |

## 变更记录

| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由原库 chunk14 翻译重组 | 百炼原库镜像 chunk14 | 编写专家 / 待终审 |
