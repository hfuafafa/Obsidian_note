# 4G 摄像机 APP 显示离线

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-CONN-002 |
| title | 4G 摄像机 APP 显示离线 |
| models | 通用 |
| firmware | any |
| audience | 终端用户 |
| severity | 重要 |
| status | 已核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：4G 摄像机（通用）
- 固件：不限
- 不适用：WiFi 设备（见 [[001-WiFi摄像机APP显示离线]]）

## 现象
4G 摄像机在 APP 中显示离线，或时断时续地离线。

## 终端用户：先做什么
1. 检查信号：在 APP 中查看信号强度；如果信号弱，把设备移到信号接收更好的位置（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk2）。
2. 检查 SIM 卡：确认 SIM 卡已正确插入、流量余额充足，并已开通数据漫游（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk2）。
3. 重启：断开电源后重新接通（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk2）。
4. 换卡测试：用一张确认正常的 SIM 卡测试，以判断问题是否出在卡上（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk2）。
5. 确认流量套餐尚未用完（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk2）。
6. 仍无法解决：联系卖家/客服，并提供 <型号、固件版本、APP 信号强度截图、现象截图>。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 查看信号、检查 SIM 卡/流量/漫游、重启、换卡测试 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk2` | B |
| 4G 设备间歇性离线通常由网络波动或运营商基站切换引起，一般会自动恢复 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk2` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由原库 chunk2 翻译重组 | 百炼原库镜像 chunk2 | 编写专家 / 待终审 |
