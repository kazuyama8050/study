#!/bin/bash

false &
wait $! # falseプロセスの終了を待ち合わせる。falseっコマンドのPIDは$!変数から得られる
# echo "falseコマンドが終了しました: $?" # wait後にfakseプロセスの戻り値は$?変数から得られる