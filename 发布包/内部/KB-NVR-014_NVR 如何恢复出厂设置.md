# NVR 如何恢复出厂设置

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-NVR-014 |
| title | NVR 如何恢复出厂设置 |
| models | 通用 |
| firmware | any |
| audience | 终端用户、B端客户 |
| severity | 重要 |
| status | 待核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 适用范围
- 型号：通用 NVR
- 固件：any
- 不适用：仅想恢复默认分辨率的情况——原文对同一手势的说法不一致（见来源表）

## 现象
用户需要把 NVR 恢复出厂设置，或询问 NVR 上的复位操作如何进行。

## 终端用户：先做什么
1. ⚠️ 此操作会清除 NVR 的配置（通道、网络设置等是否保留取决于复位方式），执行前请确认；恢复后需要重新配置网络并重新添加摄像机。
2. 方法一：在 NVR 显示器界面上按住鼠标左键 10 秒以上，直到弹出复位提示框，按提示确认（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk120）。
3. 方法二（硬件复位）：NVR 断电，按住复位键后上电，等待约 1 分钟听到「滴」声后松开，设备将重启并恢复出厂默认（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk120）。
4. 若以上方法不可用：联系卖家或客服，并提供 NVR 型号、固件版本。

## B端客户：排查与根因
- 方法二（菜单）：「系统设置」→「系统管理」→「恢复出厂设置」。注意这是简单复位，通道和网络设置可能不会被恢复；彻底复位需要通过网页界面操作（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk120）。
- 方法三（U 盘）：⚠️ 此操作会把 NVR 恢复到出厂默认，执行前请确认——把解压后的 `restore_factory_config` 文件放到 FAT32 格式的 U 盘，插入已断电的 NVR，然后上电（来源：百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk120）。
- 需向 FAE 提供（复位失败时）：NVR 型号、固件版本、所用复位方式、界面截图。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 方法一：左键长按 10 秒以上弹出复位对话框；方法二：系统设置 → 系统管理 → 恢复出厂（简单复位）；方法三：FAT32 U 盘放 `restore_factory_config` 后上电；或断电按复位键上电约 1 分钟听滴声松开 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk120` | B |
| 另一条原文写「左键长按 10 秒以上弹出默认提示框」，标题为「NVR 恢复默认分辨率」——与 chunk120 中同一手势用于恢复出厂的说法不一致，待核实 | `百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk112` | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版，由百炼原库 chunk120、chunk112 翻译重组 | 百炼原库镜像/knowledge base/docs/Camera_FAQ_Knowledge_Base.md#chunk120 | 编写专家 / 待终审 |
