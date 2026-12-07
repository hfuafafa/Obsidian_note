---
id: KB-NVR-001
title: NVR 本地有画面但 APP 看不到
category: 10-NVR与套包
audience: [终端用户, B端客户, FAE]
severity: 严重
status: 待核实
evidence_level: B
evidence:
  - 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk119
models: [通用]
firmware: any
updated: 2026-12-07
tags: [NVR, APP无画面, 云ID离线, DNS]
---

# NVR 本地有画面但 APP 看不到

> 可先重启 NVR 与 APP、升级固件并确认云 ID 在线；若 NVR 网络正常但云 ID 仍离线，按 B 端步骤检查 DNS 与后端连通性。

## 适用范围

- 型号：通用 NVR
- 固件：any
- 不适用：NVR 本地显示器也无画面的情况（需另行排查）

## 现象

NVR 接显示器本地预览正常，但在 APP 中看不到画面，或 APP 显示 NVR 离线、云 ID 离线。

## 终端用户：先做什么

1. 确认 NVR 与路由器之间的网线已插紧，NVR 显示器上的网络状态图标正常。
2. 重启 NVR（断电再上电），然后关闭并重新打开 APP。
3. 把 APP 更新到最新版本。
4. 进入 NVR 的系统信息页面，查看云 ID 是否显示在线；若显示离线，记录下来。
5. 仍无法解决：联系卖家或客服，并提供 NVR 型号、固件版本、云 ID 在线状态截图。

## B端客户：排查与根因

- 排查步骤：
  1. 检查 NVR 的网络状态是否正常（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk119）。
  2. 确认 NVR 的云 ID 是否在线（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk119）。
  3. 重启 NVR 与 APP；确认 APP 为最新版本（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk119）。
  4. 原文对「NVR 在线但无画面」的处理：按 NVR 版本信息升级到最新固件（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk119）。原文此处写作「VCR」，按上下文理解为 NVR，待核实。
- 网络正常但云 ID 离线时：
  1. 确认 NVR 固件为最新版本（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk119）。
  2. 确认 NVR 能 ping 通内网 IP；然后检查 DNS 设置——手动把 DNS 设为 `8.8.8.8`（海外）或 `114.114.114.114`（中国）；旧版本固件可能存在 DNS 问题（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk119）。
  3. 在同一局域网内的电脑上访问 `http://ngw.dvr163.com/health.html`，正常响应会显示「this is cn ngw apip server!!!」（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk119）。
  4. 以上均通过但云 ID 仍离线，向技术支持反馈（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk119）。
- 需向 FAE 提供：NVR 型号、固件版本、云 ID 状态截图、DNS 设置、`health.html` 访问结果截图。

## FAE：技术排查

> 内部信息，禁止外发。

- 判定依据：本地出图正常说明 IPC 与 NVR 通道正常，问题在 NVR 到云服务器的链路；依次验证 DNS 解析（`8.8.8.8` / `114.114.114.114`）、到 `ngw.dvr163.com` 的连通性（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk119）。
- 对策：DNS 修正后仍离线且 `health.html` 正常，按原文要求上报技术支持，由后端核查该云 ID 的注册状态（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk119）。

## 来源与证据

| 事实 | 来源 | 等级 |
|------|------|------|
| 检查网络状态、云 ID 在线、重启、更新 APP；在线无画面时升级固件 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk119` | B |
| 网络正常云 ID 离线：升级固件、ping 内网、DNS 设 `8.8.8.8`/`114.114.114.114`、访问 `ngw.dvr163.com/health.html`、仍失败上报 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk119` | B |
| 原文「Upgrade to the latest firmware according to the VCR version information」中 VCR 应为 NVR，原文表述不清，待核实 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk119` | B |

## 变更记录

| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk119 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk119 | 编写专家 / 待终审 |
