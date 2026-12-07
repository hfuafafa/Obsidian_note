# 物联网卡有地区限制、跨省后被停卡

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-NET-003 |
| title | 物联网卡有地区限制、跨省后被停卡 |
| models | 通用 |
| firmware | any |
| audience | B端客户 |
| severity | 重要 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：使用物联网卡的 4G 摄像机
- 固件：any
- 不适用：普通手机 SIM 卡

## 现象
设备在某地区使用后突然离线，查询发现物联网卡已被运营商停用。

## B端客户：排查与根因
- 根因概述：物联网卡存在地区限制，跨省漫游可能导致运营商自动停卡（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk150）。
- 高风险地区（卡被停后不可恢复）（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk150、#chunk151）：

  | 运营商 | 受限地区 |
  |-------|---------|
  | 中国移动 | 安溪/南京/龙岩（福建）、仙桃（湖北）、陆川/宾阳（广西）、东方/儋州（海南）、鞍山（辽宁）、上蔡（河南）、双峰（湖南）、德阳（四川）、茂名/饶平（广东）、余干（江西）、丰宁（河北）、普洱/西双版纳/临沧/德宏/保山/红河/文山（云南）、西藏全境、新疆全境 |
  | 中国联通（四川卓利） | 卡被停后不可恢复（原文未列具体地区） |
  | 中国电信 | 目前无地区限制 |

- 排查方法：确认设备安装地是否在上表地区内；确认所用卡的运营商。
- 需向 FAE 提供：型号、ICCID、运营商、设备安装地、停卡时间。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 物联网卡有地区限制，跨省漫游可能被自动停卡 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk150` | B |
| 中国移动受限地区清单（见正文）；中国联通（四川卓利）停卡不可恢复；中国电信目前无限制 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk150`、#chunk151 | B |
| 原文表格在 chunk150/151 处被切断，「Fengnin g (Hebei)」为单词断行，翻译已合并为「丰宁（河北）」；中国联通一行未列地区，待核实 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk151` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk150、chunk151 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk150 | 编写专家 / 待终审 |
