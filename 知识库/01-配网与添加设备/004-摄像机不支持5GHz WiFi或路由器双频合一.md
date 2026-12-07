---
id: KB-SET-004
title: 摄像机不支持 5GHz WiFi 或路由器双频合一导致配网失败
category: 01-配网与添加设备
audience: [终端用户]
severity: 普通
status: 已核实
evidence_level: B
evidence:
  - 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk11
  - 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk0
models: [通用]
firmware: any
updated: 2026-12-07
tags: [配网, WiFi, 5GHz, 2.4GHz, 双频合一]
---

# 摄像机不支持 5GHz WiFi 或路由器双频合一导致配网失败

> 可先按以下步骤排查：部分型号仅支持 2.4GHz WiFi（是否支持 5GHz 请咨询购买处卖家）；路由器若把 2.4G 和 5G 合并在同一名称下，可先拆分成两个名称再配网。

## 适用范围

- 型号：WiFi 摄像机（通用）；仅部分型号支持 2.4GHz
- 固件：不限
- 不适用：4G 设备

## 现象

摄像机无法连接 5GHz WiFi，或路由器 2.4G/5G 使用同一名称时配网失败。

## 终端用户：先做什么

1. 确认摄像机型号是否支持 5GHz WiFi；如不确定，请联系购买处的卖家确认（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk11）。
2. 若路由器把 2.4G 和 5G 合并在同一个 WiFi 名称（SSID）下，先在路由器中把它们拆分为两个不同的名称，再连接（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk11）。
3. 户外机型使用 5GHz WiFi 效果较差，建议切换到 2.4GHz WiFi 或家中其他可用的 WiFi（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk0）。
4. 仍无法解决：联系卖家/客服，并提供 <型号、固件版本、路由器设置页截图>。

## 来源与证据

| 事实 | 来源 | 等级 |
|------|------|------|
| 部分型号仅支持 2.4GHz，是否支持 5GHz 需联系卖家确认 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk11` | B |
| 路由器 2.4G/5G 合并同一 SSID 时，拆分后再配网可能有帮助 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk11` | B |
| 户外机型 5GHz 效果差，建议 2.4GHz | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk0` | B |

## 变更记录

| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由原库 chunk11、chunk0 翻译重组 | 百炼原库镜像 chunk11、chunk0 | 编写专家 / 待终审 |
