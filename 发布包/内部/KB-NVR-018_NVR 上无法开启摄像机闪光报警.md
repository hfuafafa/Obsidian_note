# NVR 上无法开启摄像机闪光报警

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-NVR-018 |
| title | NVR 上无法开启摄像机闪光报警 |
| models | 通用 |
| firmware | any |
| audience | B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：新 UI 版本 NVR；IPG5523-3W、IPG5322-3W 等摄像机
- 固件：摄像机 IPG5322-3W 4.3.44 支持；IPG5523-3W 4.2.18 不支持
- 不适用：报警音相关问题（另行排查）

## 现象
用户想在 NVR 上开启摄像机的闪光报警功能，但找不到选项或开启后不生效。

## B端客户：排查与根因
- 根因概述：NVR 开启摄像机闪光报警需要两个条件——摄像机固件支持该功能，且录像机为新 UI 版本；旧版本录像机不支持闪光报警功能（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk116）。
- 版本对照（原文已知）：IPG5523-3W 4.2.18 不支持闪光报警；IPG5322-3W 4.3.44 支持（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk116）。
- 排查方法：核对 NVR 是否为新 UI；核对摄像机型号与固件版本，低于支持版本的先升级摄像机固件再试。
- 需向 FAE 提供：NVR 型号与 UI 版本、摄像机型号与固件版本。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 需摄像机固件支持 + NVR 新 UI；旧版本不支持；IPG5523-3W 4.2.18 不支持，IPG5322-3W 4.3.44 支持 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk116` | B |
| 原文标题写「VCR Enable Camera Flash Alarm」，VCR 按上下文理解为 NVR，待核实 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk116` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk116 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk116 | 编写专家 / 待终审 |
