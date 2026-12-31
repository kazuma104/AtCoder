# ABC489 C - Meeting Room Reservation

[問題ページ](https://atcoder.jp/contests/abc489/tasks/abc489_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：予約の前か、予約の後**

## 問題の要約

N 個の部屋に、時刻 L_i から R_i まで（R_i は含まない）の予約が 1 件ずつあります。質問 (S, E) ごとに、S から E までずっと空いている部屋の数を答えてください。

- N, Q ≤ 2×10^5

## 考え方

部屋 i が空いているのは、

- 予約が、質問より前に終わる：`R_i ≤ S`
- 予約が、質問より後に始まる：`L_i ≥ E`

のどちらかです。`L_i < R_i`、`S < E` なので、両方が同時に起こることはありません。

だから、答えは「S 以下の R の個数」と「E 以上の L の個数」の合計です。R と L を別々に並べておき、二分探索で求めます。

## 小さい例で確認

入力
```text
2 2
1 3
5 8
3 5
2 6
```

出力
```text
2
0
```

3〜5 は、どちらの部屋も空いています。

## コード

```python
import sys
from bisect import bisect_left, bisect_right

data = list(map(int, sys.stdin.buffer.read().split()))
N, Q = data[0], data[1]
p = 2 + 2 * N
L = sorted(data[2:p:2])
R = sorted(data[3:p:2])
out = []
for s, e in zip(data[p::2], data[p + 1::2]):
    out.append(bisect_right(R, s) + N - bisect_left(L, e))
print("\n".join(map(str, out)))
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 終わりの時刻と始まりの時刻が同じなら、重なりません。

## 覚えておきたいこと

区間が重ならない条件は、**「前にある」か「後ろにある」**。別々に数えて足せる。
