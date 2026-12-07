# 第三方摄像机（海康、大华）接入 NVR 录像

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-NVR-007 |
| title | 第三方摄像机（海康、大华）接入 NVR 录像 |
| models | 通用 |
| firmware | any |
| audience | B端客户、FAE |
| severity | 重要 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用 NVR；海康、大华品牌的第三方 IPC
- 固件：any
- 不适用：自有品牌 IPC 的添加（见 [[005-NVR自定义添加摄像机与删除通道]]）

## 现象
把海康、大华等第三方品牌摄像机接入 NVR 后，通道添加失败、提示认证失败或无画面。

## B端客户：排查与根因
- 海康摄像机：
  1. 海康摄像机需要先激活；还需关闭「非法锁定」功能，具体咨询海康，电话 400--7005998（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk146）。
  2. 新版本海康 IPC 默认关闭 ONVIF 协议、限制第三方主机连接，需手动开启。操作一：登录海康摄像机网页 → 配置 → 网络 → 高级设置 → 集成协议，勾选启用 ONVIF，添加 ONVIF 管理员用户并保存（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk146、#chunk147）。
  3. 操作二：系统 → 安全管理 → 安全配置，若有「非法验证」选项，关闭非法验证（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk147）。
  4. 操作三：回到 NVR 的「视频管理」，编辑海康 IPC 通道，填入新建 ONVIF 用户的用户名和密码，即可正常登录（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk147）。
- 大华摄像机：
  1. 电脑浏览器输入大华摄像机 IP 登录，点击「网络设置」→「连接」→「ONVIF」，关闭登录校验；若不生效，在「安全设置」中新增一个 ONVIF 管理用户，用该账号登录（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk146）。
- 在 NVR 上：右键 →「视频管理」→ 点击「编辑通道」，填入海康/大华 IPC 对应的用户名和密码，点「确定」保存；之后将 IPC 断电重启（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk146）。
- 需向 FAE 提供：NVR 型号与固件版本、第三方摄像机品牌型号与固件版本、端口与 ONVIF 设置截图、NVR 提示截图。

## FAE：技术排查
> 内部信息，禁止外发。

- 端口参考（原文给出）：海康 IPC 端口 8000；大华 TCP 端口 37777，网页 80，RTSP 554（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk146）。
- 判定依据：认证失败 → 核对 ONVIF 用户名密码及「非法验证/登录校验」是否关闭；连接失败 → 核对上述端口（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk146）。
- 对策：按 B 端步骤处理后仍失败，收集信息升级处理。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 海康需激活并关闭非法锁定，电话 400--7005998；大华关闭 ONVIF 登录校验或新建 ONVIF 用户 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk146` | B |
| 海康端口 8000；大华 TCP 37777、网页 80、RTSP 554 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk146` | B |
| NVR 视频管理 → 编辑通道 → 填用户名密码 → 确定；IPC 断电重启 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk146` | B |
| 海康新版本需开启 ONVIF、添加 ONVIF 管理员、关闭非法验证 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk147` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk146、chunk147 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk146 | 编写专家 / 待终审 |
