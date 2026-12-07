# 二维码破损或没有二维码时如何添加设备

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-SET-106 |
| title | 二维码破损或没有二维码时如何添加设备 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：WiFi 摄像机（二维码损坏）；NVR + IPC（无二维码手动添加）
- 固件：any
- 不适用：二维码完好但找不到（见 [[105-设备二维码在哪里]]）

## 现象
- 设备机身/包装上的二维码磨损、破损，无法扫码添加。
- IPC 没有二维码，需要添加到 NVR。

## 终端用户：先做什么
1. 摄像机二维码损坏：在客服对话中输入「agent」联系客服，并提供设备的 Cloud ID，客服会生成一个新的二维码，再用新二维码扫码添加（来源：Camera_FAQ_Knowledge_Base.md#chunk251）。
2. Cloud ID 的查看位置原库未写明；不清楚时可向卖家/客服询问，并提供设备型号、机身照片。
3. NVR 添加没有二维码的 IPC：在 NVR 的「视频管理」（Video Management）中搜索该 IPC 的 IP 地址，然后手动输入配对码完成添加（来源：Camera_FAQ_Knowledge_Base.md#chunk238）。
4. 仍无法添加：联系卖家/客服，并提供设备型号、NVR 型号、IPC 的 IP 地址、界面截图。

## B端客户：排查与根因
- 规则：NVR 支持手动添加——在 NVR 的视频管理中搜索 IPC 的 IP 地址并手动输入配对码（来源：Camera_FAQ_Knowledge_Base.md#chunk238）。
- 规则：摄像机二维码损坏时，提供 Cloud ID 给客服可生成新二维码（来源：Camera_FAQ_Knowledge_Base.md#chunk251）。
- 原文表述不清，待核实：原库未说明「配对码」是什么、从哪里获取，也未说明 IPC 默认 IP 的查找方法；IPC 默认 IP 网段可参考 [[009-设备默认IP地址是多少如何查找]]。
- 需向 FAE 提供：NVR 型号与固件版本、IPC 型号、IPC IP 地址、视频管理页面截图。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| NVR 可手动添加：视频管理中搜索 IPC IP 并手动输入配对码 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk238` | B |
| 二维码损坏：联系客服并提供 Cloud ID，生成新二维码 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk251` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库翻译重组 | `Camera_FAQ_Knowledge_Base.md#chunk238`、`#chunk251` | 编写专家 / 待终审 |
