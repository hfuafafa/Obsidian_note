---
id: KB-CONN-001
title: WiFi 摄像机 APP 显示离线
category: 02-离线与掉线
audience: [终端用户]
severity: 重要
status: 待核实
evidence_level: B
evidence:
  - 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk0
  - 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk1
models: [通用]
firmware: any
updated: 2026-12-07
tags: [离线, WiFi, 信号, 复位]
---

# WiFi 摄像机 APP 显示离线

> 可先按以下步骤排查：确认摄像机在路由器 10 米内且无混凝土墙遮挡 → 断电 30 秒后重新上电 → 核对 WiFi 名称与密码并优先使用 2.4GHz → 远离金属物与强电磁干扰 → 最后复位重新添加。复位按键时长在不同条目中不一致（6 秒 / 8-10 秒），待核实。

## 适用范围

- 型号：WiFi 摄像机（通用）
- 固件：不限
- 不适用：4G 设备（见 [[002-4G摄像机APP显示离线]]）

## 现象

WiFi 摄像机在 APP 中显示离线；或 APP 显示摄像机信号弱。

## 终端用户：先做什么

1. 检查信号强度：确认摄像机与路由器距离在 10 米以内，中间没有混凝土墙；可暂时把摄像机移近路由器测试（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk1）。
2. 断电重启：断开电源，等待 30 秒后重新接通电源（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk1）。
3. 核对 WiFi 设置：确认 WiFi 名称（SSID）和密码正确；建议摄像机优先连接 2.4GHz WiFi 网络（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk1）。
4. 减少干扰：避免把摄像机放在大型金属物体或强电磁干扰源附近（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk1）。
5. 改善信号后重新连接，并观察 30 分钟内摄像机的在线状态（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk0）。
6. ⚠️ 此操作会删除设备在 APP 中的绑定并清除摄像机网络配置，复位后需要重新配网，执行前请确认。若以上调整 WiFi 后仍无效：在 APP 中删除设备，长按复位键（原文一处写 6 秒，另一处写 8-10 秒，听到提示音为止），听到提示音后重新连接 WiFi 并添加设备（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk0、#chunk1）。
7. 仍无法解决：联系卖家/客服，并提供 <型号、固件版本、现象截图>。

## 来源与证据

| 事实 | 来源 | 等级 |
|------|------|------|
| 摄像机应在路由器 10 米内、避开混凝土墙 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk1` | B |
| 断电 30 秒后重新上电 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk1` | B |
| 核对 SSID 与密码，优先连 2.4GHz | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk1` | B |
| 避开大型金属物与强电磁干扰源 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk1` | B |
| 改善 WiFi 后重新连接并观察 30 分钟在线状态 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk0` | B |
| 复位时长：chunk0 写长按 6 秒；chunk1 写 8-10 秒至听到提示音 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk0`、`#chunk1` | B（两处表述不一致，待核实） |

## 变更记录

| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由原库 chunk0、chunk1 合并翻译重组 | 百炼原库镜像 chunk0、chunk1 | 编写专家 / 待终审 |
