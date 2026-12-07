# NVR 卡在开机 Logo 不进系统

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-NVR-028 |
| title | NVR 卡在开机 Logo 不进系统 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户、FAE |
| severity | 严重 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用 NVR
- 固件：any
- 不适用：能进入系统但其他功能异常

## 现象
NVR 上电后一直停留在开机 Logo 画面，不进入系统界面，或反复重启。

## 终端用户：先做什么
1. 断电，拔掉 NVR 上的网线、硬盘和 U 盘，只保留一台显示器。
2. 上电观察 NVR 能否在不接任何外设的情况下正常开机且不再重启。
3. 若仍卡 Logo：断电再上电，重复几次，看能否进入系统。
4. 若能进入系统：立即在系统界面把软件升级到最新版本。
5. 仍无法解决：联系卖家或客服，并提供 NVR 型号、固件版本和开机画面照片/视频。

## B端客户：排查与根因
- 排查步骤：
  1. 不接任何外设（网线、硬盘、U 盘），单独接显示器，检查能否正常开机且不重启（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk141）。
  2. 断电重启几次，可能进入系统；进入后在系统界面升级到最新软件（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk141）。
  3. 原文第 3 步为内部检查项（检查内部线材与天线、按键排线），见 FAE 小节（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk141）。
- 返修判定：排除外设、多次重启仍无法进入系统的，收集信息后按返修流程处理。
- 需向 FAE 提供：NVR 型号、固件版本、是否接硬盘/网线、开机画面视频。

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk141 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk141 | 编写专家 / 待终审 |
