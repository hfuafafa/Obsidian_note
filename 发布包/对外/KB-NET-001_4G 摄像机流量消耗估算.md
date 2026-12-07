# 4G 摄像机流量消耗估算

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-NET-001 |
| title | 4G 摄像机流量消耗估算 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 普通 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：4G 摄像机
- 固件：any
- 不适用：WiFi 摄像机

## 现象
用户询问 4G 摄像机每月大概用多少流量，或反映流量消耗过快。

## 终端用户：先做什么
1. 对照下表估算自己的使用方式对应的流量：
   - 标清实时预览：约 60-80 MB/小时
   - 高清实时预览：约 300-500 MB/小时
   - 移动侦测触发云上传：约 500 MB – 2 GB/月
   - 全天连续云上传：约 3-8 GB/天
   - 不预览、不云存：约 3 GB/月（待机）
   （来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk149）
2. 注意：查看回放同样消耗流量（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk149）。
3. 若流量消耗远高于上表：记录预览时长与清晰度设置，联系卖家或客服核对。

## B端客户：排查与根因
- 说明：实际流量取决于清晰度设置与触发频率（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk149）。
- 排查方法：流量异常偏高时，核对设备清晰度档位、移动侦测灵敏度与云存储开关状态。
- 需向 FAE 提供：型号、固件版本、清晰度设置、触发频率、运营商流量明细。

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk149 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk149 | 编写专家 / 待终审 |
