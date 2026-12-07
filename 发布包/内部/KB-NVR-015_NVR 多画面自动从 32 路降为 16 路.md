# NVR 多画面自动从 32 路降为 16 路

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-NVR-015 |
| title | NVR 多画面自动从 32 路降为 16 路 |
| models | 通用 |
| firmware | any |
| audience | B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：N8232-5 及同类多路 NVR
- 固件：any
- 不适用：APP 中只显示 4 路在线（见 [[016-APP中NVR8路只显示4路在线]]）

## 现象
NVR 本地预览原本显示 32 画面，接入较多高清摄像机后自动变成 16 画面。

## B端客户：排查与根因
- 根因概述：接入大量高分辨率摄像机且场景复杂时，NVR 会自动减少多画面路数，以保护录像和核心功能（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk113）。
- 处理：降低主码流和子码流的码率可缓解该现象（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk113）。
- 需向 FAE 提供：NVR 型号、固件版本、接入路数与分辨率、码率设置。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| N8232-5 等机型高分辨率摄像机多、场景复杂时自动减少多画面路数；降低主/子码流码率可缓解 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk113` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk113 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk113 | 编写专家 / 待终审 |
