1000台有7台异常，与正常整机设备交换sensor板后恢复正常，问题定位在sensor板上，debug串口排查出未识别未挂载sensor
sensor中断  
cat /proc/interrupts  
ak_camera  
encoder-irq
![[企业微信截图_17957470983155.png]]mipierr  
cat /proc/umap/dual![](file:///C:/Users/17236/Documents/WXWork/1688855286846452/Cache/Image/2026-11/企业微信截图_17957472035670.png) cat /sys/sensor_sys/sensor_id
![](file:///C:/Users/17236/Documents/WXWork/1688855286846452/Cache/Image/2026-11/企业微信截图_17957472382218.png)

![[企业微信截图_17957473494454.png]]

![[企业微信截图_17957473583685.png]]