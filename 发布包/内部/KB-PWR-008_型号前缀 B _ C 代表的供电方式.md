# 型号前缀 B / C 代表的供电方式

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-PWR-008 |
| title | 型号前缀 B / C 代表的供电方式 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：型号前缀为 B 或 C 的摄像机
- 固件：any
- 不适用：—

## 现象
用户询问型号中的 B 或 C 前缀代表什么，或不知道自己的设备是否需要一直插电。

## 终端用户：先做什么
1. 查看机身标签或 APP 设备信息中的完整型号。
2. 对照下表：

   | 型号前缀 | 供电类型 | 使用方式 |
   |---------|---------|---------|
   | B-xxx | 电池供电 | 定期充电；不需要一直插电 |
   | C-xxx | 常电供电 | 必须一直插电 |
   （来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk170）

3. 所有 WiFi 和 4G 摄像机都有内置电池，型号前缀表示的是主要供电方式（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk170）。
4. C-xxx 机型拔掉电源后很快离线属正常；B-xxx 机型拔电即离线见 [[007-电池摄像机拔掉电源线后立即离线]]。

## B端客户：排查与根因
- 命名规则：B-xxx 电池款、C-xxx 常电款；全部 WiFi/4G 机型均带内置电池（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk170）。
- 需向 FAE 提供（命名与实际供电方式不符时）：型号、固件版本、机身标签照片。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| B-xxx 电池供电；C-xxx 常电；所有 WiFi 与 4G 摄像机均有内置电池 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk170` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk170 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk170 | 编写专家 / 待终审 |
