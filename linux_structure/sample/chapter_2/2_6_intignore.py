import signal
signal.signal(signal.SIGINT, signal.SIG_IGN)
while True:
    pass

# SIGINTシグナルを送っても（Ctrl + C）プロセスが強制終了しない