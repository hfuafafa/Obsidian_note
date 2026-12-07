# 4G 摄像机信号满格但连不上或离线

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-NET-004 |
| title | 4G 摄像机信号满格但连不上或离线 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 严重 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：4G 摄像机
- 固件：any
- 不适用：低功耗电池机因电量低离线（见 [[011-低功耗摄像机因电量低离线]]）

## 现象
4G 摄像机显示信号满格，但设备无法上线或显示离线。

## 终端用户：先做什么
1. 查看信号强度：若信号弱，把摄像机移到手机信号覆盖更好的位置。
2. 确认 SIM 卡已正确插入，芯片面朝向主板。
3. 取出 SIM 卡再重新插入几次。
4. 确认 SIM 卡已开通有效流量套餐、流量未用完——流量余额不足或为零会导致设备无法上线。
5. 重启摄像机，有时重启即可恢复连接。
6. 若问题持续，换一张 SIM 卡测试，判断是否原卡的问题。
7. 刚充值流量后，设备通常需要约半小时才能恢复在线；若半小时后仍未恢复，重启设备后再观察。
8. 仍无法解决：联系卖家或客服，并提供型号、固件版本、SIM 卡类型与运营商、APP 信号显示截图。

## B端客户：排查与根因
- 根因概述：手机信号格数与物联网设备信号强度不能直接比较，手机满格不代表设备信号正常（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk152、#chunk171）。
- 根因概述：SIM 卡插入方向错误或接触不良（原文：芯片面朝主板）（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk152）。
- 根因概述：SIM 卡无有效流量或流量余额不足（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk171）。
- 排查方法：按终端用户步骤逐项排除；换卡测试可区分是卡的问题还是设备的问题。设备离线时 APP 中的 SIM 卡状态显示可能异常，重连后会更新（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk156）。
- 需向 FAE 提供：型号、固件版本、ICCID、运营商、信号强度截图、换卡测试结果。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 手机信号与物联网设备信号不可直接比较；复位重启、检查 SIM 卡芯片朝主板、反复插拔、换卡测试 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk152` | B |
| 检查信号、重启、确认流量、换卡、查余额；充值后约半小时恢复在线，否则重启观察 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk171` | B |
| 设备离线时 SIM 卡状态显示异常，属显示问题，重连后更新 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk156` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk152、chunk171 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk152 | 编写专家 / 待终审 |
