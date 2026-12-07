# 国标（GB）远程配置后设置失效

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-NVR-021 |
| title | 国标（GB）远程配置后设置失效 |
| models | 通用 |
| firmware | any |
| audience | B端客户、FAE |
| severity | 重要 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：接入国标（GB）平台的摄像机
- 固件：any
- 不适用：非国标接入的普通配置

## 现象
通过国标平台对摄像机做远程配置后，配置没有生效或被恢复。

## B端客户：排查与根因
- 根因概述：国标远程配置后，若使用手机 APP 重启设备，会使配置失效；正确做法是对摄像机断电重启或使用远程重启工具重启（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk126）。
- 操作规范：远程配置完成 → 现场断电重启摄像机，或用远程重启工具重启 → 再核对配置是否生效（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk126）。
- 需向 FAE 提供：摄像机型号、固件版本、国标平台信息、配置项与重启方式。

## FAE：技术排查
> 内部信息，禁止外发。

- 判定依据：配置失效且现场曾用 APP 重启设备 → 按原文口径判为重启方式不当（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk126）。
- 对策：重新下发配置后改为断电/远程重启工具重启，验证配置保持。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 国标远程配置后须断电重启或远程重启工具重启，APP 重启会导致设置无效 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk126` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk126 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk126 | 编写专家 / 待终审 |
