# NVR 通道提示 IPC 认证失败或无画面

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-NVR-010 |
| title | NVR 通道提示 IPC 认证失败或无画面 |
| models | 通用 |
| firmware | any |
| audience | B端客户、FAE |
| severity | 重要 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用 NVR 与 IPC
- 固件：any
- 不适用：海康、大华第三方摄像机（见 [[007-第三方摄像机接入NVR录像]]）

## 现象
NVR 通道提示「认证失败」「网络断开」「需要更新」，或 IPC 直接接到 NVR 后无画面。

## B端客户：排查与根因
- 提示网络断开、IP 未更新到通道：
  1. 检查 IPC 与 NVR 的 IP 是否在同一网段（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk142）。
  2. 判断编码格式；把 IPC 直连 NVR 添加，以排除线路问题（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk142）。
- 无画面：
  1. 登录 IPC 网页或用 IPC 搜索工具查看 IPC 能否正常出图，排除 IPC 死机（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk142）。
  2. 检查 IPC 的连接数：超过 IPC 连接数上限（超过 3）会导致无画面（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk142）。
  3. 重启 NVR 或 IPC（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk142）。
- 提示认证失败：手动添加时提示认证失败，编辑该通道，输入 IPC 的用户名和密码（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk142）。
- 提示更新：先检查 IP 地址是否在同一网段，再确认编码格式一致，然后把版本更新到最新（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk142）。
- 需向 FAE 提供：NVR 与 IPC 型号、固件版本、双方 IP、提示截图、IPC 连接数。

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk142 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk142 | 编写专家 / 待终审 |
