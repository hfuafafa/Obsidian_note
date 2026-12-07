# 云台不转动、无法左右上下转动

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-PTZ-001 |
| title | 云台不转动、无法左右上下转动 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 重要 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：云台（PTZ）摄像机，通用
- 固件：any
- 不适用：通过 NVR 控制不了云台但其他方式可以（见 [[007-通过NVR控制不了云台]]）；云台能转但转得太频繁（见 [[002-云台摄像机频繁转动一直跟踪移动物体]]）

## 现象
- 在 APP 中点云台方向键，摄像机不转动或只能部分方向转动。
- 设备开机后云台不自检转动。
- 靠墙安装的设备，云台控制无效。

## 终端用户：先做什么
1. 用手轻轻转动摄像机，检查是否有异物卡住或机械阻挡（来源：Camera_FAQ_Knowledge_Base.md#chunk185）。
2. 若设备是靠墙安装的，检查安装时云台头部是否被墙或异物卡住（来源：Camera_FAQ_Knowledge_Base.md#chunk192）。
3. 给设备断电再上电，观察重启后云台是否恢复，以及开机时云台是否自检转动（来源：Camera_FAQ_Knowledge_Base.md#chunk185、#chunk192）。
4. 打开 APP，在设备设置中对云台进行校准，然后观察云台是否转动（来源：Camera_FAQ_Knowledge_Base.md#chunk192）。
5. 检查 APP 中的云台控制设置是否正确（原库未给出具体菜单项，待核实）（来源：Camera_FAQ_Knowledge_Base.md#chunk185）。
6. 把摄像机移近路由器后重新配网再测试（来源：Camera_FAQ_Knowledge_Base.md#chunk185）。⚠️ 重新配网需要先复位设备，会清除现有网络配置，复位后需重新添加，此步放在最后尝试。
7. 仍不转动：联系卖家/售后，并提供设备型号、固件版本、APP 版本、手动转动时的视频。

## B端客户：排查与根因
- 根因概述：原库列出的可能原因有异物卡阻（尤其靠墙安装时头部卡住）、开机自检异常、云台未校准、APP 云台设置不正确、网络配网异常，以及限位块损坏导致转动异常（来源：Camera_FAQ_Knowledge_Base.md#chunk185、#chunk192）。
- 返修判定：若用手转动有卡阻感、重启后云台不自检、APP 校准无效，或怀疑限位块损坏导致转动异常，判为硬件问题走返修（来源：Camera_FAQ_Knowledge_Base.md#chunk185、#chunk192）。
- 需向 FAE 提供：设备型号、固件版本、APP 版本、安装方式（是否靠墙）、开机自检视频、校准操作录屏。
- 原文表述不清，待核实：原库未说明「云台校准」在 APP 中的具体菜单路径，也未说明限位块损坏的判定方法。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 手动轻转检查异物；断电重启看是否恢复；移近路由器重新配网；检查 APP 云台控制设置 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk185` | B |
| 限位块损坏导致转动异常时联系售后返修 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk185` | B |
| 靠墙安装时检查头部是否卡异物；在 APP 校准云台并观察；重启观察开机自检 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk192` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库翻译重组 | `Camera_FAQ_Knowledge_Base.md#chunk185`、`#chunk192` | 编写专家 / 待终审 |
