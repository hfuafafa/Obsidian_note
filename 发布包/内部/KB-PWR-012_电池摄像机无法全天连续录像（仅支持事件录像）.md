# 电池摄像机无法全天连续录像（仅支持事件录像）

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-PWR-012 |
| title | 电池摄像机无法全天连续录像（仅支持事件录像） |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：电池供电摄像机（含 4G 电池机）
- 固件：any
- 不适用：常电机型（支持全天连续录像）

## 现象
用户在电池摄像机上找不到「全天连续录像」选项，或开启了全天录像但没有连续录像文件。

## 终端用户：先做什么
1. 确认设备是否为电池摄像机（型号前缀 B，见 [[008-型号前缀B与C的供电含义]]）。
2. 若是电池摄像机：为节省电量，只支持「事件录像」，不支持「全天连续」录像，属正常设计（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk155）。
3. 云存储同理：低功耗电池机不支持全天连续云录像，只支持事件录像（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk156）。
4. 若需要全天连续录像：联系卖家或客服咨询常电款机型。

## B端客户：排查与根因
- 根因概述：电池摄像机为省电仅支持事件录像，不支持全天连续录像（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk155）。
- 根因概述：低功耗电池机未对全天连续云存储做压力测试，不支持全天连续视频录像，仅支持事件录像（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk156）。
- 选型建议：需要全天连续录像的项目选用常电款。
- 需向 FAE 提供（有此需求时）：项目需求、型号。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 电池机仅支持事件录像，不支持全天连续录像 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk155` | B |
| 低功耗电池机未做全天连续云存储压力测试，不支持全天连续云录像 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk156` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk155、chunk156 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk155 | 编写专家 / 待终审 |
