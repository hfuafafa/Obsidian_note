---
id: KB-NVR-016
title: APP 中 NVR 8 路只显示 4 路在线
category: 10-NVR与套包
audience: [终端用户]
severity: 普通
status: 待核实
evidence_level: B
evidence:
  - 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk114
models: [通用]
firmware: any
updated: 2026-12-07
tags: [NVR, APP, 通道离线, 4路, 刷新]
---

# APP 中 NVR 8 路只显示 4 路在线

> 为保证 APP 预览流畅，软件默认预先只打开 4 路，其余显示离线；在 APP 中向下滚动并多次刷新即可恢复在线。

## 适用范围

- 型号：通用 NVR（8 路及以上）
- 固件：any
- 不适用：NVR 本地多画面自动减少（见 [[015-NVR多画面自动从32路降为16路]]）

## 现象

NVR 接了 8 路摄像机，APP 中只有 4 路显示在线，其余 4 路显示离线。

## 终端用户：先做什么

1. 在 APP 的设备/通道列表中向下滑动，并多次下拉刷新。
2. 稍等片刻后再查看其余通道是否恢复在线。
3. 若多次刷新后仍显示离线：联系卖家或客服，并提供 NVR 型号、固件版本、APP 版本和截图。

## 来源与证据

| 事实 | 来源 | 等级 |
|------|------|------|
| 为保证 APP 流畅，软件预先限制默认只开 4 路，其余显示离线，下滑多次刷新恢复 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk114` | B |

## 变更记录

| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk114 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk114 | 编写专家 / 待终审 |
