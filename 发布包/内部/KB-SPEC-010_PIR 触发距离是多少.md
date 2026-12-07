# PIR 触发距离是多少

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-SPEC-010 |
| title | PIR 触发距离是多少 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 普通 |
| status | 已核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：带 PIR 的机型（原库未区分具体型号）
- 固件：any

## 现象
- 用户反馈人走近了摄像机才开始录，或人在稍远处经过没有触发。

## 终端用户：先做什么
1. 了解规则：PIR 参考触发距离约 8 米，实际距离受环境影响（来源：Camera_FAQ_Knowledge_Base.md#chunk223）。
2. 若在 8 米以内仍经常不触发：联系卖家/客服，并提供设备型号、安装位置照片、现象描述。

## B端客户：排查与根因
- 参考参数：参考触发距离约 8 米（基于测试数据），实际距离取决于场景（来源：Camera_FAQ_Knowledge_Base.md#chunk223）。
- 需向 FAE 提供：具体型号、安装高度与角度、环境温度、测试视频。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| PIR 参考触发距离约 8 米，实际取决于场景 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk223` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库翻译重组 | `Camera_FAQ_Knowledge_Base.md#chunk223` | 编写专家 / 待终审 |
