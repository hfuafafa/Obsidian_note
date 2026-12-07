---
id: KB-SET-103
title: 如何添加 WiFi 摄像机
category: 01-配网与添加设备
audience: [终端用户, B端客户]
severity: 普通
status: 待核实
evidence_level: B
evidence:
  - 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk236
models: [通用]
firmware: any
updated: 2026-12-07
tags: [配网, WiFi, 添加设备, 二维码]
---

# 如何添加 WiFi 摄像机

> 可先按以下步骤操作：APP 点「+」→ 扫描设备二维码 → 按提示输入 WiFi 密码 → 等待设备连接。配网时手机和摄像机要在同一个 WiFi 下，WiFi 密码不含特殊字符，WiFi 频段为 2.4GHz。

## 适用范围

- 型号：WiFi 摄像机（通用）
- 固件：any
- 不适用：4G 设备（见 [[001-4G设备添加流程]]）；添加失败（见 [[104-添加设备失败怎么办]]）；二维码问题（见 [[105-设备二维码在哪里]]、[[106-二维码破损或没有二维码时如何添加设备]]）

## 现象

- 新用户第一次把 WiFi 摄像机添加到 APP，不知道操作顺序。

## 终端用户：先做什么

1. 打开 APP，点击「+」添加设备（来源：Camera_FAQ_Knowledge_Base.md#chunk236）。
2. 扫描设备上的二维码，二维码位置见 [[105-设备二维码在哪里]]（来源：Camera_FAQ_Knowledge_Base.md#chunk236）。
3. 按提示输入 WiFi 密码（仅 WiFi 机型）（来源：Camera_FAQ_Knowledge_Base.md#chunk236）。
4. 等待设备连接完成（来源：Camera_FAQ_Knowledge_Base.md#chunk236）。
5. 连接失败时逐项核对（来源：Camera_FAQ_Knowledge_Base.md#chunk236）：
   - 配网过程中手机和摄像机连接的是同一个 WiFi；
   - WiFi 密码中不含特殊字符；
   - WiFi 频段为 2.4GHz。
6. 仍无法添加：见 [[104-添加设备失败怎么办]]，或联系卖家/客服并提供设备型号、现象截图。

## B端客户：排查与根因

- 添加流程：APP「+」→ 扫码 → 输入 WiFi 密码 → 等待连接（来源：Camera_FAQ_Knowledge_Base.md#chunk236）。
- 配网三项前提：手机与摄像机同一 WiFi、WiFi 密码不含特殊字符、WiFi 为 2.4GHz 频段（来源：Camera_FAQ_Knowledge_Base.md#chunk236）。
- 云台机型的开机顺序（原文为机翻，按最合理顺序整理）：摄像机通电 → 等待自检转动结束 → 复位，听到复位提示音 → 再次等待云台自检结束 → 扫码添加；原文表述不清，待核实（来源：Camera_FAQ_Knowledge_Base.md#chunk236）。
- 需向 FAE 提供：设备型号、固件版本、APP 版本、WiFi 名称/频段、配网失败提示截图。

## 来源与证据

| 事实 | 来源 | 等级 |
|------|------|------|
| APP「+」→ 扫码 → 输入 WiFi 密码 → 等待连接 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk236` | B |
| 前提：同一 WiFi、密码无特殊字符、2.4GHz | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk236` | B |
| 云台机型：通电等自检 → 复位听提示音 → 再等自检 → 扫码；原文表述不清，待核实 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk236` | B |

## 变更记录

| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库翻译重组 | `Camera_FAQ_Knowledge_Base.md#chunk236` | 编写专家 / 待终审 |
