# 添加设备时提示用户名或密码错误

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-SET-011 |
| title | 添加设备时提示用户名或密码错误 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 重要 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用
- 固件：不限
- 不适用：无

## 现象
添加设备验证时，APP 提示「用户名或密码错误」。

## 终端用户：先做什么
1. 在 APP 设备列表页下拉刷新设备，让 APP 重新读取设备密码并重新连接（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk31）。
2. 若下拉刷新无效，清除 APP 缓存后重新打开 APP（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk31）。
3. 仍无法解决：联系卖家/客服，并提供 <型号、固件版本、现象截图>。

## B端客户：排查与根因
- 根因概述：通过平台添加设备后，系统会自动为设备生成一个临时密码；APP 未读取到该设备密码，导致提示用户名或密码错误（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk31）。
- 需向 FAE 提供：<型号、固件版本、APP 提示截图>。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 添加设备后自动生成临时密码，APP 未读取到密码时提示用户名或密码错误；处理：下拉刷新或清除 APP 缓存 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk31` | B（原文表述不清，待核实） |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由原库 chunk31 翻译重组 | 百炼原库镜像 chunk31 | 编写专家 / 待终审 |
