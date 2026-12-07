# 电池款与常电款摄像机的区别（含是否有备用电源）

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-PWR-006 |
| title | 电池款与常电款摄像机的区别（含是否有备用电源） |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用（电池款与常电款）
- 固件：any
- 不适用：—

## 现象
用户不知道该选电池款还是常电款，或询问电池款是否有备用电源。

## 终端用户：先做什么
1. 对照下表选择：

   | 对比项 | 电池款 | 常电款 |
   |-------|-------|-------|
   | 电源 | 内置电池 + 太阳能 | 持续接电源 |
   | 录像方式 | 事件录像（空闲时休眠） | 全天连续录像 |
   | 休眠 | 有（PIR 唤醒） | 无 |
   | 高级功能 | 有限 | 完整支持 |
   | 适用场景 | 没有插座的位置 | 有插座的位置 |
   （来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk165）

2. 电池款可以一直插电使用，但如果安装位置有插座，建议直接选用常电款（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk165）。
3. 设备内置电池，没有备用电池；电池为可充电电池，可以补充电量（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk167）。
4. 有选型疑问：联系卖家或客服说明安装环境。

## B端客户：排查与根因
- 选型说明：电池款不支持全天连续录像，高级功能有限（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk165）。
- 备用电源说明：设备配备内置电池、无备用电源，可充电补充（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk167）。原文「can be replenished with a rechargeable battery」表述含糊，待核实。
- 需向 FAE 提供（选型咨询时）：项目供电条件、功能需求。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 电池款 vs 常电款对比表；有插座建议选常电款 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk165` | B |
| 内置电池、无备用电源、可充电补充（原文含糊） | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk167` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk165、chunk167 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk165 | 编写专家 / 待终审 |
