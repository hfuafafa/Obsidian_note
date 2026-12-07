# 如何查看录像回放（APP 与电脑客户端）

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-REC-006 |
| title | 如何查看录像回放（APP 与电脑客户端） |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用
- 固件：any
- 不适用：回放没有声音（见 [[005-录像回放没有声音]]）；需要把录像保存到手机（见 [[007-如何下载录像到手机]]）

## 现象
- 用户不知道在 APP 或电脑客户端的哪个入口查看历史录像。
- 点击回放后加载不出来。

## 终端用户：先做什么
1. 手机 APP：打开 APP，点设备进入实时画面，点「回放」按钮，选择要查看的日期和时间。（来源：Camera_FAQ_Knowledge_Base.md#chunk54）
2. 区分两种回放：SD 卡回放查看存储卡中的本地录像；云回放查看云端存储的录像。（来源：Camera_FAQ_Knowledge_Base.md#chunk54）
3. 回放加载失败时，先检查手机或摄像机的网络连接。（来源：Camera_FAQ_Knowledge_Base.md#chunk54）
4. 电脑客户端：登录后选择对应设备，双击画面进入高清预览模式；点左下角的「回放」，选择要回放的日期，选中后出现进度条；用鼠标滚轮可放大或缩小进度条，找到位置后把蓝色时间进度条拖到该处即可观看。（来源：Camera_FAQ_Knowledge_Base.md#chunk62）

## B端客户：排查与根因
- 回放加载失败时原文给出的排查方向为网络连接，未给出其他原因。（来源：Camera_FAQ_Knowledge_Base.md#chunk54）
- 原文另有一条针对某运营商定制平台 APP 的说明：该平台的设计是只能打开已绑定云存储的设备来查看对应的视频回放。该条原文表述不清，适用范围与「TF 卡回放」的关系待核实。（来源：Camera_FAQ_Knowledge_Base.md#chunk38）
- 需向 FAE 提供：型号、固件版本、所用 APP 或客户端版本、回放失败截图、设备网络类型。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 某运营商定制平台 APP 只能打开已绑定云存储的设备查看回放 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk38` | B（原文表述不清，待核实） |
| APP 回放入口、SD 卡回放与云回放的区别、加载失败先查网络 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk54` | B |
| 电脑客户端回放操作步骤 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk62` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由 #chunk54 #chunk62 #chunk38 合并翻译重组；#chunk38 表述不清，整卡标待核实 | #chunk38 #chunk54 #chunk62 | 编写专家 / 待终审 |
