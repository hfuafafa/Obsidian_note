现象：不开机串口卡在wifi驱动加载失败，WiFi串口没有打印，硬件看是WiFi的芯片有虚焊

![[0c7b3b1c6967d508bf926ca2f50e1c5d_compress(1).jpg]]
![[4349c3cb6cc3f5c466d3691346da22e2_compress(1).jpg]]
![[5f3c0314e3a1ae108b5b551022796ea7_compress(1).jpg]]

WiFi模块引脚损坏这个没有，硬件是量对地阻抗判断有损坏
测试现象是WiFi模块给SOC上电，但是SOC没有起来

原因：wifi驱动加载失败，是由于wifi模块虚焊导致，补焊后排查发现wifi侧有个io损坏，随后更换wifi。刚才测试程序起不来是由于硬件排查wifi模块问题时，把控制aov的电阻吹开了，所以soc起不来，把电阻焊回去就可以了，至于版本到时候看客户出货的是什么版本，重新升个级就行