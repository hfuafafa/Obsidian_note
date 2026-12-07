# ONVIF 测试工具对 040 设备无画面

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-NVR-009 |
| title | ONVIF 测试工具对 040 设备无画面 |
| models | 通用 |
| firmware | any |
| audience | B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：040 普通电动云台机
- 固件：any
- 不适用：其他型号的 ONVIF 接入问题

## 现象
用 ODM 标准 ONVIF 测试工具连接 040 设备时不出画面。

## B端客户：排查与根因
- 根因概述：040 普通电动云台机支持 ONVIF 协议；ODM 标准测试工具不支持 H.265 编码格式，因此无画面（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk127）。
- 处理：用 IPC 测试工具把设备编码格式改为 H.264，再用 ODM 测试工具即可出图（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk127）。原文未给出测试工具名称与修改入口，待核实。
- 需向 FAE 提供：设备型号、固件版本、所用测试工具名称与版本、编码格式。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 040 支持 ONVIF；ODM 标准测试工具不支持 H.265，改 H.264 后可出图 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk127` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk127 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk127 | 编写专家 / 待终审 |
