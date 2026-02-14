import os
while True:
    os.getppid()
    
## 論理CPU番号を指定して実行
## taskset -c 0 python3 ./1_4_syscall_inf_loop.py 

## 指定した論理CPUの命令実行割合を出力
## sar -P 0 1 1

## ユーザモードが50%、システムモードが50%くらい
## os.getppid() でシステムコールを絶え間なく発行するようになった