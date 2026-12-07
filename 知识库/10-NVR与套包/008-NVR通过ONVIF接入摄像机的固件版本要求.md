---
id: KB-NVR-008
title: NVR 通过 ONVIF 接入摄像机的固件版本要求
category: 10-NVR与套包
audience: [B端客户]
severity: 普通
status: 待核实
evidence_level: B
evidence:
  - 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk172
models: [通用]
firmware: any
updated: 2026-12-07
tags: [NVR, ONVIF, 固件版本, 3.6.6.0]
---

# NVR 通过 ONVIF 接入摄像机的固件版本要求

> 只要 NVR 支持 ONVIF 协议且摄像机固件版本为 3.6.6.0 或以上，NVR 即可支持接入；原文语句不完整，待核实。

## 适用范围

- 型号：支持 ONVIF 协议的 NVR；固件 3.6.6.0 及以上的摄像机
- 固件：摄像机 3.6.6.0 或以上
- 不适用：海康、大华第三方品牌摄像机（见 [[007-第三方摄像机接入NVR录像]]）

## 现象

用户询问 NVR 用 ONVIF 协议接入摄像机时，对摄像机固件版本有什么要求。

## B端客户：排查与根因

- 结论：NVR 支持 ONVIF 协议，且摄像机固件版本为 3.6.6.0 或更高时，NVR 即可支持接入（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk172）。原文末尾「the video recorder can support the」语句残缺，未说明支持的具体内容，待核实。
- 排查方法：核对摄像机固件版本，低于 3.6.6.0 时先升级再接入。
- 需向 FAE 提供（接入失败时）：NVR 与摄像机型号、双方固件版本、ONVIF 端口。

## 来源与证据

| 事实 | 来源 | 等级 |
|------|------|------|
| NVR 支持 ONVIF 且摄像机固件 ≥ 3.6.6.0 时可支持接入 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk172` | B |
| 原文语句残缺，原文表述不清，待核实 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk172` | B |

## 变更记录

| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk172 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk172 | 编写专家 / 待终审 |
