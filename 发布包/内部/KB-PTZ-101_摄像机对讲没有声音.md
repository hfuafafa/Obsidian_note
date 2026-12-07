# 摄像机对讲没有声音

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-PTZ-101 |
| title | 摄像机对讲没有声音 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 重要 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用（带对讲功能的机型）
- 固件：any
- 不适用：6 寸变焦球机（无音频输入线，不支持喇叭，见 [[104-6寸变焦球机不支持外接喇叭]]）；对讲有回声（见 [[102-对讲有回声啸叫或持续杂音]]）

## 现象
在 APP 中按住对讲键说话，摄像机端不发声；或摄像机端说话，手机端听不到。

## 终端用户：先做什么
1. 打开手机的设置，找到 APP 的权限管理，确认「麦克风」权限已开启。
2. 打开 APP 进入实时预览，点击画面上的对讲（说话）按钮，按住后再说话。
3. 确认手机音量已打开，并将手机与摄像机保持在有效距离内（室外约 5 米，内置扬声器有效距离 3-5 米，见 [[103-对讲有效距离是多少]]）。
4. 确认摄像机扬声器能正常发声（例如触发提示音时能否听到）。
5. 仍无法解决：联系卖家或客服，并提供型号、固件版本、APP 版本、手机型号和现象录屏。

## B端客户：排查与根因
- 根因概述：APP 未获得麦克风权限时手机端语音无法采集（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk102）。
- 根因概述：对讲键未正确按下或操作路径不对——对讲需在实时预览中点击对讲按钮（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk102）。
- 根因概述：摄像机扬声器本身不工作（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk102）。
- 超出有效距离（室外约 5 米，内置扬声器 3-5 米）时对讲效果下降属正常（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk104）。
- 需向 FAE 提供：型号、固件版本、APP 版本、手机型号与系统版本、现象录屏。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 对讲需 APP 麦克风权限、扬声器正常、在实时预览中按对讲键 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk102` | B |
| 对讲有效距离：室外约 5 米，内置扬声器 3-5 米 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk104` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk102、chunk104 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk102 | 编写专家 / 待终审 |
