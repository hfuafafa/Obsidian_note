基于版本5.6.0.4新增apn：
需定制【america.bics】APN  
ICCID:893204  
MCC/MNC:20809
![[tclcel卡产测配置.zip]]
修改后的json
![[APNLIST.json]]

验证方式：让客户在对应地区插上sim卡后上网

客户在国内验证：同一个固件，同一设备，插上同样ccid的sim卡检查发现apn会不一致（2台），将sim卡交换后恢复正常
![[Pasted image 20261204093149.png]]
QCCID|NK_QuectelAt_GetDynamicPdpContext
![[企业微信截图_17961779276399.png]]
由于当时线上排查的时候看不出明显异常，插入tf卡抓log后发现如上对比

将sim交叉后，现象未变化，也就是跟着模组走
![[Pasted image 20261214014656.png]]