不走nvr 单独上线也不能出图 但是能控制。![[8fc148ba-a02c-4230-953b-8dbe998a81a8.jpg]]1000台有7台异常，与正常整机设备交换sensor板后恢复正常，问题定位在sensor板上，debug串口排查出未识别未挂载sensor

具体debu日志：
查sensor中断  
cat /proc/interrupts  
ak_camera  
encoder-irq
![[企业微信截图_17957470983155.png]]mipierr  
cat /proc/umap/dual![](file:///C:/Users/17236/Documents/WXWork/1688855286846452/Cache/Image/2026-11/企业微信截图_17957472035670.png) cat /sys/sensor_sys/sensor_id
![](file:///C:/Users/17236/Documents/WXWork/1688855286846452/Cache/Image/2026-11/企业微信截图_17957472382218.png)

![[企业微信截图_17957473494454.png]]

![[企业微信截图_17957473583685.png]]
![[8400b70f-e29a-483c-a696-2bd7251eac02.jpg]]
![[d3c607ef-ca66-453e-84b5-fbc1e02ebc43.jpg]]![[9805f8af-6cc1-4a32-ae18-3560c4c34431.jpg]]

原因：拧螺丝拧花导致铜皮跟信号线短接