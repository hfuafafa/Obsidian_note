---
id: KB-SPEC-008
title: RTSP 取流地址格式是什么
category: 13-规格参数速查
audience: [B端客户]
severity: 普通
status: 已核实
evidence_level: B
evidence:
  - 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk220
models: [通用]
firmware: any
updated: 2026-12-07
tags: [RTSP, 取流, 端口]
---

# RTSP 取流地址格式是什么

> 可先按以下格式回答：`rtsp://user:password@ipaddr:port/chN_M.264`，默认用户名 `admin`、密码为空，端口 `80` 或 `554`；`N` 为通道号，`M` 中 0 是主码流、1 是子码流。

## 适用范围

- 型号：IPC、4 路 NVR、8 路 NVR（其他路数原库未写明）
- 固件：any

## 现象

- 集成商需要用 VLC、NVR 或第三方平台通过 RTSP 拉取摄像机或 NVR 的视频流，询问地址怎么写。

## B端客户：排查与根因

- 地址格式：`rtsp://user:password@ipaddr:port/chN_M.264`（来源：Camera_FAQ_Knowledge_Base.md#chunk220）。

| 参数 | 默认值 | 说明 |
|------|-------|------|
| user | `admin` | 用户名 |
| password | （空） | 密码 |
| ipaddr | — | 设备 IP 地址 |
| port | `80` 或 `554` | 端口号 |
| N | IPC 为 `0`；4 路 NVR 为 `0-3`；8 路 NVR 为 `0-7` | 通道号 |
| M | `0` = 主码流；`1` = 子码流 | 码流编号 |

- 示例（来源：Camera_FAQ_Knowledge_Base.md#chunk220）：
  - 主码流：`rtsp://ip:port/ch0_0.264`
  - 子码流：`rtsp://ip:port/ch0_1.264`
- 注意：若用户修改过设备密码，password 需填当前密码；密码中不支持的特殊字符见 [[109-密码中不能使用哪些特殊字符]]（来源：Camera_FAQ_Knowledge_Base.md#chunk29）。
- 需向 FAE 提供（按格式仍取不到流时）：设备型号、固件版本、所用的完整地址（隐去密码）、播放器报错截图。

## 来源与证据

| 事实 | 来源 | 等级 |
|------|------|------|
| 格式 `rtsp://user:password@ipaddr:port/chN_M.264`，默认 admin/空密码，端口 80 或 554 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk220` | B |
| 通道号 N：IPC 0；4 路 0-3；8 路 0-7；M：0 主码流、1 子码流 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk220` | B |
| 示例 `rtsp://ip:port/ch0_0.264`、`rtsp://ip:port/ch0_1.264` | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk220` | B |

## 变更记录

| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库翻译重组 | `Camera_FAQ_Knowledge_Base.md#chunk220` | 编写专家 / 待终审 |
