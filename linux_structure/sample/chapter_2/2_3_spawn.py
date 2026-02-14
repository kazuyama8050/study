import os

os.posix_spawn("/bin/echo", ["echo", "echo", "posix_spawnによって生成しました"], {})
print("echoコマンドを生成しました")