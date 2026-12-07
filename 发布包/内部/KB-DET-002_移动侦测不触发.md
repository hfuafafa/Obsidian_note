# 移动侦测不触发

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-DET-002 |
| title | 移动侦测不触发 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 重要 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用（含低功耗机型）
- 固件：any
- 不适用：夜间移动跟踪失效（见 [[003-夜间移动跟踪失效]]）；车辆引擎盖发热引起误触发（见 [[004-汽车引擎盖发热导致PIR误触发]]）

## 现象
- 有人经过摄像机前，但 APP 没有收到报警，也没有触发录像。
- 人形侦测识别不准。

## 终端用户：先做什么
1. 打开 APP → 摄像机设置 → 移动侦测报警，确认移动侦测开关已打开（见 [[001-如何开启或关闭移动侦测与人形侦测]]）。（来源：Camera_FAQ_Knowledge_Base.md#chunk69）
2. 在设置中调高侦测灵敏度。（来源：Camera_FAQ_Knowledge_Base.md#chunk69）
3. 确认摄像机固件已更新到最新版本。（来源：Camera_FAQ_Knowledge_Base.md#chunk69）
4. 低功耗机型：确认设备没有处于深度休眠状态。（来源：Camera_FAQ_Knowledge_Base.md#chunk69）
5. 检查摄像机的安装角度和视野是否覆盖目标区域。（来源：Camera_FAQ_Knowledge_Base.md#chunk69）
6. 为提高人形检测准确率，可按以下建议调整：
   - 安装高度推荐 2–3 米，俯角 15–30 度朝下。
   - 避免镜头正对强光源或反光表面。
   - 清除视野内的遮挡物。
   - 保证光线充足，夜间开启红外。
   - 设置合适的侦测区域和灵敏度等级。
   （来源：Camera_FAQ_Knowledge_Base.md#chunk69）
7. 仍无法解决：联系卖家或客服，并提供型号、固件版本、移动侦测设置页截图、安装位置照片。

## B端客户：排查与根因
- 原文列出的检查项：移动侦测开关、灵敏度、固件版本、低功耗设备深度休眠、安装角度与视野。（来源：Camera_FAQ_Knowledge_Base.md#chunk69）
- 人形检测准确率的安装建议：高度 2–3 米、俯角 15–30 度、避开强光与反光面、清除遮挡、夜间红外、设置侦测区域与灵敏度。（来源：Camera_FAQ_Knowledge_Base.md#chunk69）
- 原文未说明深度休眠的判定方法与退出方式，待核实。（来源：Camera_FAQ_Knowledge_Base.md#chunk69）
- 需向 FAE 提供：型号、固件版本、灵敏度与侦测区域截图、安装高度与角度、问题发生的时间段与现场照片。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 移动侦测不触发的五项检查 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk69` | B |
| 人形检测准确率安装建议（2–3 米、15–30 度等） | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk69` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，翻译重组自 #chunk69 | #chunk69 | 编写专家 / 待终审 |
