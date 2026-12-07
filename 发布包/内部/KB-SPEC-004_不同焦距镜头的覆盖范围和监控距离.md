# 不同焦距镜头的覆盖范围和监控距离

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-SPEC-004 |
| title | 不同焦距镜头的覆盖范围和监控距离 |
| models | 通用 |
| firmware | any |
| audience | B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：4mm 定焦、2.8mm/12mm 双目球机、6 寸变倍云台、双目光学变倍机型
- 固件：any

## 现象
- 用户或集成商选型时询问某种镜头能看多宽、多远，或需要估算覆盖一片区域要装几台。

## B端客户：排查与根因
- 参考参数（来源：Camera_FAQ_Knowledge_Base.md#chunk215）：

| 镜头类型 | 覆盖范围 | 观看距离 |
|---------|---------|---------|
| 4mm 镜头 | 约 40 平方米 | 室内 / 小面积 |
| 2.8mm 双目球机 | — | 5-10m |
| 12mm 双目球机 | — | 20-30m |
| 6 寸变倍云台 | 远距离 | 延伸范围 |
| 双目光学变倍 | 延伸范围 | 延伸监控 |

- 人脸识别距离：白天约 5m；红外夜视模式下图像为黑白，会降低人脸识别效果（来源：Camera_FAQ_Knowledge_Base.md#chunk215）。
- 安装数量估算：4mm 镜头摄像机可覆盖 40 平方米的区域，完整监控一英亩（acre）土地约需 17-20 台（来源：Camera_FAQ_Knowledge_Base.md#chunk242）。
- 原文表述不清，待核实：原表「Coverage」与「Viewing Distance」两列内容不对应（如 6 寸变倍云台两列分别写「远距离」「延伸范围」），上表按原表直译。
- 需向 FAE 提供：具体型号、安装场景照片、需要覆盖的距离/面积。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 4mm 约 40 平方米、室内/小面积；2.8mm 双目 5-10m；12mm 双目 20-30m | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk215` | B |
| 人脸识别白天约 5m，红外夜视黑白图像会降低人脸识别 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk215` | B |
| 4mm 镜头覆盖 40 平方米，一英亩需 17-20 台 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk242` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库翻译重组 | `Camera_FAQ_Knowledge_Base.md#chunk215`、`#chunk242` | 编写专家 / 待终审 |
