# ABC035 C - オセロ

[問題ページ](https://atcoder.jp/contests/abc035/tasks/abc035_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：いもす法**

## 問題の要約

黒 0 が上を向いた N 個の駒があります。区間 [l, r] を全部裏返す操作を Q 回行った後の盤面を求めてください。

- N, Q ≤ 200000

## 考え方

駒の向きは、**裏返された回数が奇数か偶数か**だけで決まります。だから、各駒が何回裏返されたかを数えます。

区間に1ずつ足す操作なので、**いもす法**が使えます。

1. l に +1、r+1 に −1 を書き込む
2. 左から順に足していくと、各駒の裏返された回数になる
3. 奇数なら `1`、偶数なら `0`

## 小さい例で確認

入力
```text
5 2
1 4
3 5
```

出力
```text
11001
```

回数は 1, 1, 2, 2, 1 です。奇数の所が 1 になります。

## コード

```python
import sys
from itertools import accumulate
input = sys.stdin.readline

N, Q = map(int, input().split())
diff = [0] * (N + 2)
for _ in range(Q):
    l, r = map(int, input().split())
    diff[l] += 1
    diff[r + 1] -= 1

times = list(accumulate(diff))
print("".join(str(t % 2) for t in times[1:N + 1]))
```

計算量：O(N + Q)

## 間違えやすいところ

- 毎回、区間の駒を1つずつ裏返すと、最悪 4×10^10 回になります。

## 覚えておきたいこと

「反転」は回数の**偶数・奇数**。区間への操作は**いもす法**。
