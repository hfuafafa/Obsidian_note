![[kp2pshell工具挂载.doc]]
方法2实际一条指令不够完善，两台新电脑（win10/win11）都会出现
“无法安装 显示C:\Users\17236# wsl --install已禁止(403)。”
需要
wsl --install --web-download

相关log：
C:\Users\17236# wsl --install --web-download
正在下载: 适用于 Linux 的 Windows 子系统 3.0.5
正在安装: 适用于 Linux 的 Windows 子系统 3.0.5
已安装 适用于 Linux 的 Windows 子系统 3.0.5。
正在安装 Windows 可选组件: VirtualMachinePlatform
部署映像服务和管理工具
版本: 10.0.26100.9549
映像版本: 10.0.26300.9974
启用一个或多个功能
[==========================100.0%==========================]
操作成功完成。
请求的操作成功。直到重新启动系统前更改将不会生效。
请求的操作成功。直到重新启动系统前更改将不会生效。
C:\Users\17236# 

![[11.16/attachments/kp2pshell(1) 1]]

![[11.16/attachments/kp2pshell]]

常见错误码对应现象：
-310 公司内部某个ip过于频繁请求连接服务器，触发了服务器的保护机制就拉黑
-362 设备离线