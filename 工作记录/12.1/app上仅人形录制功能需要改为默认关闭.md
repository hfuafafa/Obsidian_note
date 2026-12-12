![[e6e45dbd-a95f-4b5b-8043-e7cd309d96f5 1.jpg]]
![[Pasted image 20261202092248.png]]
=====================================================================  
需求内容：将设备"仅人形录像"关闭  
  
修改指令  
app_cmd.sh Config set $.System.WorkMode.IndoorMode true  
app_cmd.sh Config set $.Product.Default.System/WorkMode/IndoorMode true  
  
核查指令  
grep -n -i IndoorMode /etc/jffs2/json/System.json  
grep -n -i "System/WorkMode/IndoorMode" /etc/jffs2/odm/product.json  
=====================================================================
![[修改指令.txt]]