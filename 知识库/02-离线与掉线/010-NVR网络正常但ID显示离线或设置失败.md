---
id: KB-CONN-010
title: NVR 网络正常但 ID 显示离线或设置失败
category: 02-离线与掉线
audience: [B端客户]
severity: 重要
status: 待核实
evidence_level: B
evidence:
  - 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk16
  - 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk17
models: [通用]
firmware: any
updated: 2026-12-07
tags: [NVR, ID离线, DNS, 网段, 一键上网]
---

# NVR 网络正常但 ID 显示离线或设置失败

> 目前资料表述不清，可先按以下步骤排查：NVR 软件版本过低时升级到最新版本；3.0 系统可将设备 DNS 改为 `8.8.8.8` 或更换路由器；NVR 与路由器 IP 不在同一网段时手动改为同网段，或通过「一键上网 → 自动配置」重新联网。

## 适用范围

- 型号：NVR（通用；原文提及 2.0 设备与 3.0 系统）
- 固件：不限
- 不适用：单独的 WiFi/4G 摄像机

## 现象

NVR 所在网络正常，但 NVR 的 ID 显示离线，或网络设置失败。

## B端客户：排查与根因

- 根因一：网络正常但 ID 离线，多数情况是 NVR 软件版本过低，需升级到最新版本（多为 2.0 设备）；若是 3.0 系统，需把设备 DNS 修改为 `8.8.8.8`，或更换使用的路由器（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk16）。
- 根因二：无法访问网关，是 NVR 的 IP 地址与路由器 IP 地址不在同一网段，需手动修改为同一网段（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk16）。
- 自动配置操作（原文表述不清，待核实）：鼠标右键 →「视频管理」→ 删除所有摄像机使画面全无 → 鼠标右键 →「一键上网」→ 点击「自动配置」，会自动连接互联网；再进入「视频管理」搜索摄像机，点击「一键添加」即可添加成功（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk16、#chunk17）。
- 若仍不成功：用一根单独的网线连接 NVR 与路由器，再点击「自动配置」查看是否可用；需确认路由器是接在路由器还是光猫上，若接在光猫上，需要插在光猫的千兆网口（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk17）。
- 根因三：DNS 解析失败，处理方式同上（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk17）。
- DNS 推荐地址（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk17）：

| DNS 类型 | 推荐地址 |
|------|------|
| 主 DNS（海外） | `8.8.8.8` |
| 备用 DNS（国内） | `114.114.114.114` |

- 需向 FAE 提供：<NVR 型号、固件版本、NVR IP/网关/子网掩码、路由器型号、网络拓扑说明>。

## 来源与证据

| 事实 | 来源 | 等级 |
|------|------|------|
| 网络正常但 ID 离线多为 NVR 版本过低，升级最新版本；3.0 系统改 DNS `8.8.8.8` 或换路由器 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk16` | B |
| 无法访问网关为 NVR 与路由器 IP 不在同网段，手动改为同网段 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk16` | B |
| 视频管理删除全部摄像机 → 一键上网 → 自动配置 → 视频管理搜索 → 一键添加 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk16`、`#chunk17` | B（原文表述不清，待核实） |
| 单独网线连 NVR 与路由器再自动配置；光猫需插千兆网口 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk17` | B |
| DNS 推荐：主 `8.8.8.8`（海外）、备用 `114.114.114.114`（国内） | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk17` | B |

## 变更记录

| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由原库 chunk16、chunk17 合并翻译重组 | 百炼原库镜像 chunk16、chunk17 | 编写专家 / 待终审 |
