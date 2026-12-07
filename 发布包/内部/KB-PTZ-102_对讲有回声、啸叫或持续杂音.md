# 对讲有回声、啸叫或持续杂音

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-PTZ-102 |
| title | 对讲有回声、啸叫或持续杂音 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用（带对讲功能的机型）
- 固件：any
- 不适用：对讲完全无声（见 [[101-摄像机对讲没有声音]]）

## 现象
对讲时听到自己的回声、刺耳啸叫，或摄像机扬声器持续发出「滋滋」杂音。

## 终端用户：先做什么
1. 降低手机扬声器音量。
2. 手机与摄像机之间保持一定距离；观看实时预览时，尽量离设备 10 米以上或在另一个房间观看——离摄像机太近会产生回声（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk103）。
3. 若摄像机扬声器音量可调，适当降低摄像机端音量。
4. 手机由扬声器模式切换为听筒模式。
5. 不要在摄像机旁边使用对讲功能，否则会产生回声或啸叫（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk103）。
6. 若摄像机持续发出杂音（电流声），将设备断电后重新上电（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk103）。
7. 仍无法解决：联系卖家或客服，并提供型号、固件版本、现象录屏或录音。

## B端客户：排查与根因
- 根因概述：在摄像机附近观看预览或使用对讲，手机外放与摄像机扬声器互相拾音，产生回声或啸叫（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk103）。
- 根因概述：摄像机周围有强磁场或强电流干扰时，摄像机会持续发出杂音（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk103）。
- 根因概述：电流声可通过断电重启消除（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk103）。
- 排查方法：将设备移至远离强电设备的位置，断电重启后对比杂音是否消失；在远离摄像机的位置对讲，对比回声是否消失。
- 需向 FAE 提供：型号、固件版本、安装环境说明（附近是否有强电设备）、现象录音。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 降低手机音量、拉开距离、降低摄像机音量、改用听筒可减轻回声 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk103` | B |
| 离设备至少 10 米或换房间观看预览可避免回声；在摄像机旁对讲会产生回声或啸叫 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk103` | B |
| 强磁场、强电流干扰导致持续杂音；断电重启可消除电流声 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk103` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk103 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk103 | 编写专家 / 待终审 |
