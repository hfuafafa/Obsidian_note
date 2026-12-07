# 4G 摄像机 APP 显示信号弱但手机信号满格

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-CONN-003 |
| title | 4G 摄像机 APP 显示信号弱但手机信号满格 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 普通 |
| status | 已核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：4G 摄像机（通用）
- 固件：不限
- 不适用：WiFi 设备

## 现象
手机在同一位置显示 4G 信号满格，但 APP 中摄像机的信号显示为弱。

## 终端用户：先做什么
1. 了解原因：手机与摄像机虽然都是 4G，但两者使用的天线和频段可能不同，同一位置不同频段的信号强度本身就有差异；手机信号格数按手机自身标准显示，与摄像机的判定标准不同，所以手机满格不代表摄像机位置也是满格（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk13）。
2. 检查安装位置：摄像机通常装在墙角、屋檐下等位置，周围有墙体或金属遮挡，也会影响接收（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk13）。
3. 同时检查安装位置周围是否有金属遮挡物或信号盲区（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk13）。
4. ⚠️ 此操作会清除摄像机的网络配置，复位后需要重新配网，执行前请确认。复位设备，然后断电重启，让设备重新搜索网络（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk13）。
5. 若重启后信号仍然弱，说明该位置的 4G 覆盖可能确实较弱，可考虑调整安装位置（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk13）。
6. 仍无法解决：联系卖家/客服，并提供 <型号、固件版本、APP 信号强度截图、安装位置照片>。

## B端客户：排查与根因
- 根因概述：手机与摄像机的天线和 4G 频段可能不同，信号强度判定标准也不同，两者不可直接比较；安装位置的墙体或金属遮挡也会影响接收（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk13）。
- 排查方法：复位并断电重启让设备重新搜网；检查安装位置周围有无金属遮挡或信号盲区（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk13）。
- 需向 FAE 提供：<型号、固件版本、SIM 卡运营商与频段信息、APP 信号强度截图>。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 手机与摄像机天线/频段可能不同，信号显示标准不同，不可直接比较 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk13` | B |
| 摄像机安装位置常有墙体或金属遮挡影响接收 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk13` | B |
| 处理：复位并断电重启重新搜网；检查金属遮挡与信号盲区；仍弱则考虑调整安装位置 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk13` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由原库 chunk13 翻译重组 | 百炼原库镜像 chunk13 | 编写专家 / 待终审 |
