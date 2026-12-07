# 摄像机/NVR 网线规格与最大长度要求

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-CONN-011 |
| title | 摄像机/NVR 网线规格与最大长度要求 |
| models | 通用 |
| firmware | any |
| audience | B端客户 |
| severity | 普通 |
| status | 已核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用（有线接入的摄像机与 NVR）
- 固件：不限
- 不适用：无

## 现象
客户询问设备网线应使用什么规格、最长可以拉多远；或使用 4 芯线后出现网络不稳定。

## B端客户：排查与根因
- 网线类型：标准 8 芯双绞线（Cat5e、Cat6 或更高）（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk15）。
- 最大长度：100 米（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk15）。
- 注意：不推荐使用 4 芯网线，可能导致网络不稳定（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk15）。
- 需向 FAE 提供：<型号、网线规格与实际长度、网络拓扑说明>。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 标准 8 芯双绞线（Cat5e/Cat6 或更高），最大 100 米，不推荐 4 芯线 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk15` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由原库 chunk15 翻译重组 | 百炼原库镜像 chunk15 | 编写专家 / 待终审 |
