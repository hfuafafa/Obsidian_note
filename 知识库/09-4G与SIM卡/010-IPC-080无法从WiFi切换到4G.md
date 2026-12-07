---
id: KB-NET-010
title: IPC-080 无法从 WiFi 切换到 4G
category: 09-4G与SIM卡
audience: [B端客户]
severity: 普通
status: 待核实
evidence_level: B
evidence:
  - 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk177
models: [IPC-080]
firmware: any
updated: 2026-12-07
tags: [IPC-080, WiFi, 4G, 模式切换, 自动模式]
---

# IPC-080 无法从 WiFi 切换到 4G

> IPC-080 只在自动模式下切换网络：要从 WiFi 切到 4G，需要拔掉路由器（断开 WiFi）后设备才会切换。

## 适用范围

- 型号：IPC-080
- 固件：any
- 不适用：其他型号

## 现象

IPC-080 已插入 4G 卡，但设备一直使用 WiFi，无法切换到 4G 网络。

## B端客户：排查与根因

- 根因概述：IPC-080 仅在自动模式下进行网络切换；从 WiFi 切换到 4G 需要拔掉路由器使 WiFi 不可用（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk177）。
- 排查方法：确认设备处于自动模式；断开路由器电源/拔掉路由器后观察设备是否切换到 4G。
- 需向 FAE 提供：型号、固件版本、当前网络模式、切换前后截图。

## 来源与证据

| 事实 | 来源 | 等级 |
|------|------|------|
| IPC-080 仅在自动模式切换；WiFi 切 4G 需拔掉路由器 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk177` | B |

## 变更记录

| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk177 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk177 | 编写专家 / 待终审 |
