# 云存储迁移到其他设备的规则

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-REC-019 |
| title | 云存储迁移到其他设备的规则 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用（已开通云存储的设备）
- 固件：any
- 不适用：更换账号后云存储归属问题（原库仅说明不能跨账号转移）

## 现象
- 用户更换了摄像机，想知道原来购买的云存储能否转到新设备上。

## 终端用户：先做什么
1. 确认新设备已添加在购买云存储的同一个账号下；云存储绑定在账号上，可以迁移到同一账号下的其他符合条件的设备，不能转移给其他账号。（来源：Camera_FAQ_Knowledge_Base.md#chunk50）
2. 打开 APP，等待 2 分钟。（来源：Camera_FAQ_Knowledge_Base.md#chunk50）
3. 点「回放」，进入云回放，点「迁移」按钮。（来源：Camera_FAQ_Knowledge_Base.md#chunk50）
4. 迁移后仍无云录像：参考 [[014-购买云存储后没有云录像]]。

## B端客户：排查与根因
- 规则一：云存储与购买账号绑定，与具体设备无关。（来源：Camera_FAQ_Knowledge_Base.md#chunk50）
- 规则二：可迁移到同一账号下其他符合条件的设备，不可转移到不同账号。（来源：Camera_FAQ_Knowledge_Base.md#chunk50）
- 规则三：每个云存储套餐同一时间只能绑定一台设备。（来源：Camera_FAQ_Knowledge_Base.md#chunk50）
- 原文步骤中「打开 APP 等待 2 分钟」的目的未说明，待核实。（来源：Camera_FAQ_Knowledge_Base.md#chunk50）
- 需向 FAE 提供：型号、原设备与新设备的型号、订单状态截图、迁移页面截图。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 云存储绑定账号、可同账号迁移、不可跨账号、一套餐一设备；迁移步骤 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk50` | B（「等待 2 分钟」原因不明，待核实） |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，翻译自 #chunk50 | #chunk50 | 编写专家 / 待终审 |
