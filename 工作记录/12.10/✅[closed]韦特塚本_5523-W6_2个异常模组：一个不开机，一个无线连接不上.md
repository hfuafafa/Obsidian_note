不开机问题串口无任何输出，排查供电
![[e4d8aecf-1ff4-4eaf-abaf-5d632c19e886.jpg|253]]
该二极管被击穿导致的不工作，怀疑线材有被大电压打击的可能，更换后恢复

无线连接不上问题，客户为定制app，即"DevOemName":   "CAM_VIEW"
cat /etc/jffs2/config/device.json
{  
        "DevModel":     "SUN-IPC",  
        "DevMagic":     "AK3918AV100_C5_JFSDK_WIFI6_ZB_CAMVIEW",  
        "DevName":      "HD IPCAM",  
        "DevHardVer":   "573130",  
        "DevSoftVer":   "4.10.6.0",  
        "DevSerialId":  "Z7E18449446821",  
        "DevCloudId":   "",  
        "DevOemName":   "CAM_VIEW",  
        "DevOemId":     "",  
        "DevOemSN":     "573130",  
        "DevUid":       "",  
        "UserKey":      ""  
}
[root@anyka ~]$ cat /firmware_build
串口排查发现wifi模块未正常工作（关键log未保留记录），更换整个wifi模块后正常连接

下一步：将异常wifi模块重新替换回去，验证是否虚焊问题