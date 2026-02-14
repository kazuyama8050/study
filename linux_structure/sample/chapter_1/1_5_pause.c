#include <unistd.h>

int main() {
    pause();
    return 0;
}

// 静的ライブラリとリンクさせる
// cc -static -o pause 1_5_pause.c

// プログラムサイズと共有ライブラリとのリンク
// ls -l pause
// ldd pause
//// プログラムサイズは640KiB
//// 共有ライブラリはリンクされていない

/**
# ll pause
    -rwxr-xr-x 1 root root 646640 Jun  1 18:27 pause*
# ldd pause
	not a dynamic executable
*/


// 共有ライブラリとリンクさせる
// cc -o pause 1_5_pause.c

// プログラムサイズと共有ライブラリとのリンク
// ls -l pause
// ldd pause
//// プログラムサイズは9KiB
//// 共有ライブラリはリンクされている（libcを動的リンクしている）

/**
# ll pause
-rwxr-xr-x 1 root root 8856 Jun  1 18:30 pause*
# ldd pause
	linux-vdso.so.1 (0x0000ffffb07f2000)
	libc.so.6 => /lib/aarch64-linux-gnu/libc.so.6 (0x0000ffffb05f0000)
	/lib/ld-linux-aarch64.so.1 (0x0000ffffb07b9000)
*/