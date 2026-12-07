# 摄像机不录像

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-REC-004 |
| title | 摄像机不录像 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 严重 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用（含电池供电低功耗机型）
- 固件：any
- 不适用：购买云存储后没有云录像（见 [[014-购买云存储后没有云录像]]）；能录但回放无声（见 [[005-录像回放没有声音]]）

## 现象
- 摄像机实时画面正常，但回放中没有录像或录像时有时无。
- 电池机型长时间没有产生录像。

## 终端用户：先做什么
1. 检查 SD 卡：确认卡已插入、APP 能识别、且已格式化；不识别时参考 [[001-摄像机不识别SD卡]]。（来源：Camera_FAQ_Knowledge_Base.md#chunk53）
2. 在 APP → 设备设置 → 存储设置 → 本地存储空间 中查看 SD 卡状态；状态正常但容量已满时先格式化。
   ⚠️ 此操作会清空 SD 卡上全部录像，执行前请确认。（来源：Camera_FAQ_Knowledge_Base.md#chunk59）
3. 检查录像开关：确认 APP 录像设置中已开启录像，并已选择「移动侦测录像」或「连续录像」中的一种（见 [[009-如何设置录像模式]]）。（来源：Camera_FAQ_Knowledge_Base.md#chunk53，#chunk56）
4. 若是移动侦测录像：确认移动侦测功能已打开（见 [[001-如何开启或关闭移动侦测与人形侦测]]）。（来源：Camera_FAQ_Knowledge_Base.md#chunk53）
5. 若是云录像：确认摄像机联网正常，且云存储已生效（见 [[014-购买云存储后没有云录像]]）。（来源：Camera_FAQ_Knowledge_Base.md#chunk53）
6. 电池机型请对照当前供电模式判断是否属于正常现象：
   - 常电模式（始终录像）：持续不间断录像，仅插电时支持，且电量需高于 50%。
   - 低功耗模式（最佳录像）：未触发时待机；触发后开始录像，录像持续到最后一次触发之后，最长 3 分钟；若持续有人活动，会重新触发并继续录像。
   - 省电模式（最佳省电）：未触发时待机；触发后录像时长固定为 10 秒，可在「智能侦测录像时长」中修改（原文一处写可改为 20 秒，另一处写可改为 20 秒、30 秒，待核实）。
   （来源：Camera_FAQ_Knowledge_Base.md#chunk60，#chunk61）
7. WiFi 机型未联网、4G 机型不在线时也会向卡内录像：只要摄像机通电且插有格式化为 FAT32 的存储卡，就会自动录像到卡上，可取出卡用电脑查看。（来源：Camera_FAQ_Knowledge_Base.md#chunk65）
8. 仍无法解决：联系卖家或客服，并提供型号、固件版本、录像设置页截图、供电模式。

## B端客户：排查与根因
- 开通了云存储不会关闭本地 SD 卡录像，两者可以同时工作；出现「有云录像但无卡录像」时不应归因于云存储。（来源：Camera_FAQ_Knowledge_Base.md#chunk53）
- 电池机型的录像行为由供电模式决定：常电模式需插电且电量高于 50%；低功耗模式触发后录到最后一次触发后、最长 3 分钟；省电模式固定 10 秒。（来源：Camera_FAQ_Knowledge_Base.md#chunk60）
- 触发条件（原文表述）：室外机型为 PIR 触后图像检测到人形；室内机型为 PIR 触发后图像检测到人形或移动。原文同时出现「人形」与「人脸」两种说法，具体以固件实际表现为准，待核实。（来源：Camera_FAQ_Knowledge_Base.md#chunk60）
- 省电模式录像时长可改值原文前后不一致（20 秒 / 20 秒、30 秒），待核实。（来源：Camera_FAQ_Knowledge_Base.md#chunk60）
- 需向 FAE 提供：型号、固件版本、录像模式与供电模式截图、SD 卡状态截图、问题发生时间段。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 不录像的四项检查：SD 卡、录像开关、智能侦测、网络；云存储不关闭本地录像 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk53` | B |
| 常电 / 低功耗 / 省电三种模式的录像行为；省电模式 10 秒可改 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk60` | B（原文机翻混乱，待核实） |
| 持续有人活动会重新触发录像 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk61` | B |
| WiFi 不联网 / 4G 不在线时仍录像到 FAT32 存储卡 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk65` | B |
| 存储设置路径与 SD 卡状态判断 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk59` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由 #chunk53 #chunk60 #chunk61 #chunk65 合并翻译重组；低功耗模式原文机翻混乱，整卡标待核实 | #chunk53 #chunk59 #chunk60 #chunk61 #chunk65 | 编写专家 / 待终审 |
