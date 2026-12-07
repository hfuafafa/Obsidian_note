# 电池摄像机续航时间有多长

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-PWR-001 |
| title | 电池摄像机续航时间有多长 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：电池供电摄像机（型号前缀 B，见 [[008-型号前缀B与C的供电含义]]）
- 固件：any
- 不适用：常电机型（型号前缀 C）

## 现象
用户询问电池摄像机一次充电能用多久，或反映电池很快耗尽。

## 终端用户：先做什么
1. 对照使用情况估算续航：
   - 频繁触发（每天多次移动报警）：可能只能维持几天。
   - 触发较少（每天几次）：10 天到半个月。
   - 4G 低功耗摄像机连续工作：数小时（取决于电池容量）。
   （来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk161）
2. 低功耗设备在空闲时进入休眠以节省电量，这是正常现象，不是故障（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk161）。
3. 若续航明显低于上述范围：参考 [[011-低功耗摄像机因电量低离线]] 检查安装位置与触发频率，或联系卖家/客服并提供型号、固件版本。

## B端客户：排查与根因
- 根因概述：电池续航很大程度上取决于使用情况，触发越频繁续航越短（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk161）。
- 排查方法：续航异常时核对每日触发次数、智能侦测灵敏度、太阳能板安装角度（见 [[010-太阳能板不充电]]）。
- 需向 FAE 提供：型号、固件版本、每日触发次数、灵敏度设置、是否配太阳能板。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 频繁触发仅几天；少量触发 10 天到半个月；4G 低功耗连续工作数小时 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk161` | B |
| 低功耗设备空闲进入休眠属正常 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk161` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk161 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk161 | 编写专家 / 待终审 |
