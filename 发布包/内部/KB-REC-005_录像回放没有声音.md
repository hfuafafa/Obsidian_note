# 录像回放没有声音

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-REC-005 |
| title | 录像回放没有声音 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 重要 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用（支持录音的摄像机；含被添加到录像机 NVR 的场景）
- 固件：any
- 不适用：实时画面也没有声音（本卡仅覆盖「实时有声、回放无声」或「回放无声」）

## 现象
- 实时画面声音正常，但回放录像没有声音。
- 摄像机被添加到录像机后，SD 卡里的录像只有画面没有声音。

## 终端用户：先做什么
1. 打开 APP → 设备设置 → 录像设置，确认「录制声音」已开启。（来源：Camera_FAQ_Knowledge_Base.md#chunk57，#chunk65）
2. 确认这台摄像机是否曾被添加到录像机（NVR）或其他设备上；若是，请先在该设备上删除这台摄像机。（来源：Camera_FAQ_Knowledge_Base.md#chunk57）
3. 完成第 2 步后回放仍无声音：对摄像机执行复位。
   ⚠️ 此操作会恢复摄像机出厂设置，执行前请确认；复位后需要重新配网并重新添加设备。（来源：Camera_FAQ_Knowledge_Base.md#chunk57，#chunk66）
4. 仍无法解决：联系卖家或客服，并提供型号、固件版本、录像设置页截图、是否接入录像机的说明。

## B端客户：排查与根因
- 原因一：设备录像设置中未开启「录制声音」。（来源：Camera_FAQ_Knowledge_Base.md#chunk57）
- 原因二：摄像机被添加到录像机后，录像机会修改摄像机的音频格式，导致存储卡中的视频只能录到画面、录不到声音；摄像机与录像机可以同时存储，但卡内录像会失去音频。（来源：Camera_FAQ_Knowledge_Base.md#chunk66）
- 原文另一条排查建议：通过录像机的「视频备份」功能，选择对应通道与时间，检索视频文件并备份，用于对比确认备份文件中是否有声音；备份需使用 FAT32 格式的 U 盘，备份文件为 AVI 格式，需用 VLC 或 POT player 播放。原文该段与「回放无声」的关系表述不清，待核实。（来源：Camera_FAQ_Knowledge_Base.md#chunk64）
- 需向 FAE 提供：型号、固件版本、是否接入录像机及录像机型号、录像设置截图、无声录像文件样例（脱敏）。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 检查「录制声音」是否开启；被添加到 NVR 或其他设备后音频格式可能改变，需移除并复位摄像机 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk57` | B |
| 视频备份需 FAT32 U 盘，备份文件为 AVI，需用 VLC / POT player 播放；原文同时重复了「录制声音」与移除复位两步 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk64` | B（原文表述不清，待核实） |
| 摄像机接入录像机后录像机会修改摄像机音频格式，导致卡内视频无声音 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk66` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由 #chunk57 #chunk64 #chunk66 三条合并翻译重组 | #chunk57 #chunk64 #chunk66 | 编写专家 / 待终审 |
