# 排障通用流程与日志采集

## 知识信息

| 字段 | 值 |
|---|---|
| id | KB-REF-005 |
| title | 排障通用流程与日志采集 |
| models | 通用 |
| firmware | any |
| audience | FAE |
| severity | 普通 |
| status | 已核实 |
| evidence_level | B |
| updated | 2026-12-07 |

## 一、排障顺序
| 步骤 | 检查内容 | 常用手段 |
|------|---------|---------|
| 1 供电 | 电池电压、适配器规格、充电时长 | 量电池电压（充满约 4.2 V）；充电 1 小时后再启动 |
| 2 网络 / 信号 | ping 丢包、WiFi/4G 信号、错误码 | `ping -s 400 -c 9 <IP>`；错误码 `-310` 表示网络需代理 |
| 3 固件与配置 | 固件版本、产测配置、产品能力配置 | `cat /etc/jffs2/odm/product.json`、`cat /etc/jffs2/mcu_oem.json` |
| 4 日志 | 开机日志、内核日志、APP 日志 | 串口 / TF 卡 `debug.ini` / `guiapp.log` |
| 5 换件定位 | 与正常整机交换板卡（sensor 板、WiFi 模块） | 交换后恢复即锁定 |

## 二、日志采集方法
| 方法 | 适用 | 操作 | 来源 |
|------|------|------|------|
| 串口 | 不开机、卡开机、卡自检 | 接串口看开机日志（停在 WiFi 驱动 / sensor 自检 / 分区挂载） | 工作记录/12.2、12.3 |
| TF 卡 `debug.ini` | 运行期异常、离线、推图失败 | 把 `debug.ini` 放入 `/mnt/tf/` 抓日志；日志 `xxx.log` 在 `/mnt/tf/`；`myget /mnt/tf/xxx.log` 下载；`fast` 为快起日志 | 工作记录/11.28 |
| 循环重启抓内核日志 | 偶发问题 | debug 文件放 TF 卡，循环重启 3 次、间隔 2 分钟 | 工作记录/11.26 |
| 后台日志 | 耗电、电量 | `guiapp.log`（看电池电压、唤醒工作时长） | 工作记录/12.1 |
| TF 卡对比日志 | APN 等配置问题 | 插入 TF 卡抓 log 后对比两台设备 | 工作记录/11.20 |

## 三、常用命令与路径
详见 [[20261125-通用-常用配置与日志路径速查]]。

```bash
# sensor 是否挂载
cat /proc/interrupts            # 关注 ak_camera、encoder-irq
cat /proc/umap/dual             # MIPI 错误
cat /sys/sensor_sys/sensor_id   # sensor ID
```

## 四、临时验证配置
把 `custom.json` 放入 TF 卡根目录后 `reboot`，可触发参数定制；验证用 `cat /etc/jffs2/json/System.json`、`cat /etc/jffs2/mcu_oem.json`（见 [[20261125-通用-TF卡custom.json临时验证配置]]）。

## 来源与证据
| 事实 | 来源 | 等级 |
|------|------|------|
| 各排障手段 | 见上表逐行 | B |

## 变更记录
| 日期 | 版本 | 变更内容 | 依据 | 编写/审核 |
|------|------|---------|------|----------|
| 2026-12-07 | V1.0 | 首版 | FAE 工作记录 | 知识库编写专家 / 待终审 |
