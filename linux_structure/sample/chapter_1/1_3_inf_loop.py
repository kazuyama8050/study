while True:
    pass

## taskset -c <論理CPU番号> <コマンド>
## taskset -c 0 python3 ./1_3_inf_loop.py

## 上記をバックグラウンドで起動させつつ、CPUコア0がどのような水類の処理をしているか確認
## sar -P 0 1 1 

## ユーザーモードでのCPU使用率がほぼ100%となる