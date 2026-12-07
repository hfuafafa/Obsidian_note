# SD 卡提示需要格式化，但卡内录像还要保留

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-REC-002 |
| title | SD 卡提示需要格式化，但卡内录像还要保留 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 重要 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用（使用 micro SD 卡的摄像机）
- 固件：any
- 不适用：卡内录像不需要保留的情况，直接格式化即可（见 [[001-摄像机不识别SD卡]]）

## 现象
- 摄像机或 APP 提示 SD 卡需要格式化，但卡内有尚未备份的录像。

## 终端用户：先做什么
1. 先不要在 APP 或摄像机上点击格式化，给摄像机断电后取出 SD 卡。（来源：Camera_FAQ_Knowledge_Base.md#chunk35）
2. 用读卡器把 SD 卡接到电脑上，直接浏览并复制卡内的视频文件；原文说明这种情况下录像通常仍可读取。（来源：Camera_FAQ_Knowledge_Base.md#chunk35）
3. 若电脑无法读取卡内文件，可使用数据恢复软件尝试恢复（原文附有一篇恢复教程链接，此处不转载）。（来源：Camera_FAQ_Knowledge_Base.md#chunk35）
4. 录像备份完成后，如仍需继续使用该卡，可通过以下任一方式格式化为 FAT32 或 exFAT：
   - APP：设备设置 → 存储设置 → SD 卡管理 → 格式化。
   - 电脑：用读卡器连接后格式化为 FAT32 或 exFAT。
   ⚠️ 此操作会清空 SD 卡上全部录像，执行前请确认已完成备份。（来源：Camera_FAQ_Knowledge_Base.md#chunk33）
5. 格式化后摄像机仍提示格式化：更换一张符合规格的 SD 卡（见 [[001-摄像机不识别SD卡]]）。

## B端客户：排查与根因
- 提示格式化的直接原因原文未说明；可确认的事实是：取出卡后录像通常仍可通过电脑读取。（来源：Camera_FAQ_Knowledge_Base.md#chunk35）
- 处理原则：先保数据、后格式化；格式化入口为 APP「设备设置 → 存储设置 → SD 卡管理 → 格式化」或电脑格式化为 FAT32/exFAT。（来源：Camera_FAQ_Knowledge_Base.md#chunk33）
- 需向 FAE 提供：型号、固件版本、提示格式化的界面截图、SD 卡品牌/容量/文件系统、电脑读取结果。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 提示格式化时，取出卡用读卡器接电脑，录像通常仍可读取；无法读取时用数据恢复软件 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk35` | B |
| 格式化路径：APP「设备设置 → 存储设置 → SD 卡管理 → 格式化」；或电脑格式化为 FAT32/exFAT | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk33` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由 #chunk35（提示格式化需恢复录像）与 #chunk33（如何格式化 SD 卡）合并翻译重组 | #chunk33 #chunk35 | 编写专家 / 待终审 |
