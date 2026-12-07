# 如何删除云存储录像

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-REC-011 |
| title | 如何删除云存储录像 |
| models | 通用 |
| firmware | any |
| audience | 终端用户 |
| severity | 普通 |
| status | 已核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用（已开通云存储的设备）
- 固件：any
- 不适用：删除 SD 卡本地录像（见 [[010-如何删除SD卡上的录像]]）

## 现象
- 用户想删除云端某一天或某个时间段的录像。

## 终端用户：先做什么
⚠️ 删除后对应日期的云端录像将无法恢复，执行前请确认。

1. 打开 APP，点设备进入实时画面。（来源：Camera_FAQ_Knowledge_Base.md#chunk58，#chunk76）
2. 点「云存储」，选择要删除的具体日期。（来源：Camera_FAQ_Knowledge_Base.md#chunk58，#chunk76）
3. 点「删除」。注意：只能按天删除，不能单独删除某一天内的具体时间段。（来源：Camera_FAQ_Knowledge_Base.md#chunk58，#chunk76）
4. 不手动删除时，云端录像会在订阅期结束后自动删除。（来源：Camera_FAQ_Knowledge_Base.md#chunk76）

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 实时画面 → 云存储 → 选日期 → 删除；只能按天删 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk58` | B |
| 云端录像订阅期结束后自动删除；可删某天不可删某时刻 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk76` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由 #chunk58 与 #chunk76 中云存储部分合并翻译重组 | #chunk58 #chunk76 | 编写专家 / 待终审 |
