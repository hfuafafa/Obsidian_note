---
id: KB-NET-002
title: 4G 摄像机支持哪种 SIM 卡及 APN 设置
category: 09-4G与SIM卡
audience: [终端用户, B端客户]
severity: 普通
status: 待核实
evidence_level: B
evidence:
  - 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk150
  - 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk151
models: [通用]
firmware: any
updated: 2026-12-07
tags: [4G, SIM卡, 物联网卡, CAT1, APN, 5G卡]
---

# 4G 摄像机支持哪种 SIM 卡及 APN 设置

> 设备采用 4G CAT1 模组，支持全网通 SIM 卡；推荐使用专用物联网流量卡，5G 物联网卡可用但只以 4G 模式工作。

## 适用范围

- 型号：4G 摄像机（4G CAT1 模组）
- 固件：any
- 不适用：WiFi 摄像机

## 现象

用户询问 4G 摄像机能用手机卡、物联网卡还是 5G 卡，或需要配置 APN。

## 终端用户：先做什么

1. 参照下表确认所用卡类型是否兼容：

   | SIM 卡类型 | 是否兼容 | 说明 |
   |-----------|---------|------|
   | 普通手机 SIM 卡 | 是 | 可能不支持物联网专用功能 |
   | 专用物联网流量卡 | 是 | 推荐使用，更稳定 |
   | 5G 物联网卡 | 是 | 只以 4G 模式工作（向下兼容） |
   | 九安 5G 物联网卡 | 是 | 需配置白名单，请咨询技术支持 |
   （来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk150）

2. 若使用九安 5G 物联网卡，联系技术支持配置白名单后再使用。
3. 若卡片兼容但无法上网：见 [[004-4G摄像机信号满格但连不上或离线]] 排查。
4. 仍无法解决：联系卖家或客服，并提供型号、固件版本、SIM 卡类型与运营商。

## B端客户：排查与根因

- 规格：设备使用 4G CAT1 模组，支持全网通 SIM 卡（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk150）。
- APN 配置（原文表格）：APN 为 `gdltwy4g07s.5ggd.gziot`（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk151）。⚠️ 原文未说明该 APN 适用于哪个运营商/哪种卡以及配置入口，待核实。
- 需向 FAE 提供：型号、固件版本、SIM 卡类型、运营商、ICCID、APN 设置。

## 来源与证据

| 事实 | 来源 | 等级 |
|------|------|------|
| 4G CAT1 模组，全网通；普通手机卡/物联网卡/5G 物联网卡/九安 5G 卡均兼容；九安 5G 卡需白名单 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk150` | B |
| APN `gdltwy4g07s.5ggd.gziot` | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk151` | B |
| APN 适用范围原文未说明，原文表述不清，待核实 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk151` | B |

## 变更记录

| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk150、chunk151 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk150 | 编写专家 / 待终审 |
