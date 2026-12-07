# NVR 录像没有声音

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-NVR-012 |
| title | NVR 录像没有声音 |
| models | 通用 |
| firmware | any |
| audience | B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用 NVR（接入带音频的 IPC）
- 固件：any
- 不适用：对讲无声音（见 [[101-摄像机对讲没有声音]]）

## 现象
NVR 回放录像时没有声音，只有画面。

## B端客户：排查与根因
- 根因概述：通道未开启「录制音频」时，录像只有画面（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk123）。
- 排查步骤：
  1. 检查每个摄像机通道的「录制音频」是否已开启（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk123）。
  2. 通过 NVR 菜单：在 NVR 上点击右键 →「系统设置」→「通道设置」，把该通道的「视频」改为「音视频混合」，点击「应用」，之后录像即带声音（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk123）。
- 需向 FAE 提供：NVR 型号、固件版本、IPC 型号、通道设置页截图。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 检查各通道「录制音频」是否开启 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk123` | B |
| 右键 → 系统设置 → 通道设置 → 视频改为音视频混合 → 应用 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk123` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk123 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk123 | 编写专家 / 待终审 |
