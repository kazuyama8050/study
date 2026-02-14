package main

import (
	"fmt"
)

func main() {
	fmt.Println("hello world")
}

// ビルド
// go 1_1_hello.go

// 実行
// ./1_1_hello

// straceを出力
// strace -o hello.log ./1_1_hello

// ログの中身確認
// cat hello.log 