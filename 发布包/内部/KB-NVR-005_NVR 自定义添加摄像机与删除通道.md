# NVR 自定义添加摄像机与删除通道

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-NVR-005 |
| title | NVR 自定义添加摄像机与删除通道 |
| models | 通用 |
| firmware | any |
| audience | B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用 NVR（含 POE NVR）
- 固件：any
- 不适用：海康、大华等第三方品牌摄像机的具体对接步骤（见 [[007-第三方摄像机接入NVR录像]]）

## 现象
用户需要在 NVR 上手动指定 IP 添加摄像机，或删除 NVR 中某一个已添加的摄像机通道；POE NVR 打不开「视频管理」。

## B端客户：排查与根因
- 自定义添加：进入 NVR「视频管理」→「编辑通道」→ 勾选「开启」→ 输入摄像机 IP 地址；第三方摄像机填写其 ONVIF 协议端口（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk130）。
- 删除某一个摄像机：在 NVR 本地进入「视频管理」，在已添加通道列表中选中要删除的摄像机（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk130）。原文未写删除确认步骤，待核实。
- POE NVR：POE 录像机直连模式下不支持打开「视频管理」，需在「网络设置」中切换为正常模式后打开（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk130）。
- 需向 FAE 提供（添加失败时）：NVR 与摄像机型号、固件版本、摄像机 IP 与 ONVIF 端口、提示截图。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 视频管理 → 编辑通道 → 开启 → 输入 IP；第三方填 ONVIF 端口 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk130` | B |
| 视频管理中选择已添加通道删除摄像机 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk130` | B |
| POE NVR 直连模式不支持视频管理，需在网络设置中切到正常模式 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk130` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk130 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk130 | 编写专家 / 待终审 |
