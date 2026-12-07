# 摄像机不识别 SD 卡（提示无 SD 卡）

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-REC-001 |
| title | 摄像机不识别 SD 卡（提示无 SD 卡） |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 严重 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用（使用 micro SD 卡本地存储的摄像机）
- 固件：any
- 不适用：云存储录像问题（见 [[013-云存储是什么、如何收费]]）

## 现象
- APP 存储设置中显示「无 SD 卡」或摄像机提示需要格式化。
- 插入了 SD 卡但摄像机不录像。

## 终端用户：先做什么
1. 核对 SD 卡是否符合要求：文件系统 FAT32 或 exFAT、速度等级 Class 10 及以上、容量 16GB–128GB（原文另一处写「最大 128GB」），推荐使用高耐久（High Endurance）的 HC 或 XC 类型卡。（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk31，#chunk59）
2. 打开 APP → 设备设置 → 存储设置 → 本地存储空间，查看 SD 卡状态。（来源：Camera_FAQ_Knowledge_Base.md#chunk59）
3. 若显示「无 SD 卡」：给摄像机断电，取出 SD 卡后重新插入（插卡前请保持断电状态），再通电查看。（来源：Camera_FAQ_Knowledge_Base.md#chunk59）
4. 若 SD 卡状态正常但容量已满：在 APP 中格式化 SD 卡。路径：设备设置 → 存储设置 → 格式化。
   ⚠️ 此操作会清空 SD 卡上全部录像，执行前请确认；如需保留录像，请先参考 [[002-SD卡提示需要格式化但录像还要保留]]。
   （来源：Camera_FAQ_Knowledge_Base.md#chunk32，#chunk59）
5. 用另一张符合规格的 SD 卡替换测试，判断是否为卡本身损坏。（来源：Camera_FAQ_Knowledge_Base.md#chunk32）
6. 仍无法解决：联系卖家或客服，并提供型号、固件版本、存储设置页截图、所用 SD 卡的品牌与容量。

## B端客户：排查与根因
- 常见原因一：SD 卡规格不符（非 FAT32/exFAT、低于 Class 10 或容量超出 128GB）。（来源：Camera_FAQ_Knowledge_Base.md#chunk31，#chunk32）
- 常见原因二：SD 卡本身故障，通过换卡对比可判定。（来源：Camera_FAQ_Knowledge_Base.md#chunk32）
- 常见原因三：卡内文件系统异常或容量已满，APP 中格式化后可恢复。（来源：Camera_FAQ_Knowledge_Base.md#chunk59）
- 批量筛查方法：产线或返修前用一张已知良好的 Class 10 卡与客户退回的卡做交叉对比，记录两张卡在「存储设置 → 本地存储空间」中的状态。
- 需向 FAE 提供：型号、固件版本、存储设置页截图、SD 卡品牌/容量/文件系统、换卡对比结果。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| SD 卡要求 FAT32/exFAT、Class 10 及以上、最大 128GB，推荐高耐久 HC/XC 卡 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk31` | B |
| 不识别 SD 卡的排查顺序：核对规格 → APP 格式化 → 电脑格式化后重插 → 换卡 | `Camera_FAQ_Knowledge_Base.md#chunk32` | B |
| 在「设置 → 存储设置 → 本地存储空间」查看状态；状态正常但容量满则格式化；显示无卡则断电拔插；要求 16GB–128GB、FAT32 或 exFAT | `Camera_FAQ_Knowledge_Base.md#chunk59` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 SD Card Specifications / SD Card Not Recognized / Camera Cannot Record with SD Card In Use 三条合并翻译重组 | #chunk31 #chunk32 #chunk59 | 编写专家 / 待终审 |
