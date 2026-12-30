# ABC305 D - Sleep Log

[問題ページ](https://atcoder.jp/contests/abc305/tasks/abc305_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：時刻0からの睡眠時間を求めておく**

## 問題の要約

時刻の列 A があり、奇数番目は起きた時刻、偶数番目は寝た時刻です。「時刻 l から r までに寝ていた時間」という質問に Q 個答えてください。

- N, Q ≤ 2×10^5

## 考え方

`f(t)` = 時刻 0 から t までに寝ていた時間、とすると、答えは `f(r) − f(l)` です。

A の時刻ごとに、それまでの睡眠時間 `total[i]` を先に計算しておきます。

f(t) は、二分探索で「t 以下の最後の A_i」を見つけて、

- その後が「起きている時間」なら `total[i]`
- 「寝ている時間」なら `total[i] + (t − A_i)`

です。

## 小さい例で確認

入力
```text
7
0 240 720 1320 1440 1800 2160
2
480 1920
0 720
```

出力
```text
480
480
```

480〜720、1320〜1440、1800〜1920 に寝ています。

## コード

```python
import sys
from bisect import bisect_right


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = data[1:N + 1]
    total = [0] * N
    for i in range(1, N):
        total[i] = total[i - 1]
        if i % 2 == 0:  # A[i-1] に寝て、A[i] に起きた
            total[i] += A[i] - A[i - 1]

    def f(t):
        i = bisect_right(A, t) - 1
        if i % 2 == 1:  # 寝ている途中
            return total[i] + t - A[i]
        return total[i]

    q = data[N + 2:]
    print("\n".join(str(f(r) - f(l)) for l, r in zip(q[::2], q[1::2])))


main()
```

計算量：O(N + Q log N)

## 間違えやすいところ

- 0 から数えると、奇数番目が「寝た時刻」になります。

## 覚えておきたいこと

区間の合計は、**「最初から t まで」を引き算**して求める。
