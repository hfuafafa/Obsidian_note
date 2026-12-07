# 通过 NVR 控制不了云台（云台只能在 APP 等其他方式下用）

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-PTZ-007 |
| title | 通过 NVR 控制不了云台（云台只能在 APP 等其他方式下用） |
| models | 通用 |
| firmware | any |
| audience | B端客户 |
| severity | 重要 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：NVR + 支持 PTZ 的 IPC，通用
- 固件：any
- 不适用：云台在任何方式下都不转（见 [[001-云台不转动无法左右上下转动]]）

## 现象
- 摄像机在 APP 中可以控制云台转动，但在 NVR 界面上操作云台没有反应。

## B端客户：排查与根因
- 根因概述：在 NVR 上使用云台控制有两个必要条件：一是 IPC 支持 PTZ 功能，二是 IPC 使用 N1 协议添加到 NVR；通过 ONVIF 协议添加的设备不支持云台控制（来源：Camera_FAQ_Knowledge_Base.md#chunk191）。
- 排查步骤（来源：Camera_FAQ_Knowledge_Base.md#chunk191）：
  1. 确认 IPC 型号本身支持云台功能；
  2. 在 NVR 的通道/设备管理中确认该 IPC 的添加协议；
  3. 若为 ONVIF 添加，删除后改用 N1 协议重新添加再测试云台。
- 需向 FAE 提供：NVR 型号与固件版本、IPC 型号与固件版本、IPC 的添加协议、NVR 通道配置页截图。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| NVR 上用云台需 IPC 支持 PTZ 且以 N1 协议添加；ONVIF 添加的设备不支持云台控制 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk191` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库翻译重组 | `Camera_FAQ_Knowledge_Base.md#chunk191` | 编写专家 / 待终审 |
