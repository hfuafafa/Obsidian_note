# NVR 上无法调节摄像机灯光控制

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-NVR-011 |
| title | NVR 上无法调节摄像机灯光控制 |
| models | 通用 |
| firmware | any |
| audience | B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用 NVR（2.0 系统、3.0 系统）
- 固件：any
- 不适用：摄像机本身在 APP 中调节灯光（另行排查）

## 现象
在 NVR 上调节所接摄像机的灯光控制（亮度等）时无法生效，或找不到调节选项。

## B端客户：排查与根因
- 根因概述：NVR 调节灯光控制要求 IPC 是以 N1 协议添加的，这样才可调；使用 ONVIF 协议添加的设备无法调节灯光控制（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk135）。
- 2.0 系统调节入口：右键 →「颜色调节」→ 打开后即可调节（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk135）。
- 3.0 系统调节入口：在图像上单击左键 →「灯光与颜色」，点击进入后可调节灯光控制（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk135）。
- 排查方法：在「视频管理」→「编辑通道」中查看该通道的添加协议；若为 ONVIF，改用 N1 协议（搜索添加）重新接入后再试。⚠️ 此改用建议为翻译时的合理推导，原文未直接写明，待核实。
- 需向 FAE 提供：NVR 型号、系统版本（2.0/3.0）、IPC 型号与添加协议、设置页截图。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 需 IPC 以 N1 协议添加才可调灯光控制，ONVIF 添加不可调 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk135` | B |
| 2.0：右键 → 颜色调节；3.0：图像上左键 → 灯光与颜色 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk135` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk135 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk135 | 编写专家 / 待终审 |
