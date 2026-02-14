import os

ret = os.fork()
if ret == 0:
    os.execve("/bin/echo", ["echo", "forkとexecveによって生成されました"], {})
elif ret > 0:
    print("echoコマンドを生成しました")