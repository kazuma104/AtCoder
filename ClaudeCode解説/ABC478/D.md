# ABC478 D - Range Set Insertion Query

[問題ページ](https://atcoder.jp/contests/abc478/tasks/abc478_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：同じ数の区間をまとめてから、いもす法**

## 問題の要約

N 個の空の集合に、「S_L 〜 S_R の全部に X を加える」を Q 回行います。最後の、それぞれの集合の要素数を求めてください。

- N, Q ≤ 2×10^5

## 考え方

集合なので、同じ X を2回加えても、1つしか増えません。だから、X ごとに、区間を**重なりのない形にまとめて**から数えます。

操作を (X, L, R) の順に並べます。同じ X の中では、左はしの小さい順に見て、「今までにおおった右はし `end`」より右の部分だけを数えます。

- 数える範囲は、`max(L, end + 1)` 〜 R（空なら何もしない）

数える範囲には、始まりで +1、終わりの次で −1 をしておき、最後に累積和を取ります（**いもす法**）。

## 小さい例で確認

入力
```text
4 3
1 3 1
2 4 1
2 2 2
```

出力
```text
1 2 1 1
```

1 は 1〜4 の全部、2 は S_2 だけに入ります。

## コード

```python
import sys
from itertools import accumulate

data = list(map(int, sys.stdin.buffer.read().split()))
N, Q = data[0], data[1]
change = [0] * (N + 2)
now, end = 0, 0
for x, l, r in sorted(zip(data[4::3], data[2::3], data[3::3])):
    if x != now:
        now, end = x, 0
    l = max(l, end + 1)
    if l <= r:
        change[l] += 1
        change[r + 1] -= 1
        end = r
print(*list(accumulate(change))[1:N + 1])
```

計算量：O(N + Q log Q)

## 間違えやすいところ

- R が今の end より小さいときに、end を小さくしてはいけません。

## 覚えておきたいこと

「同じものは1回だけ数える」は、**種類ごとに区間の和集合**にしてから足す。
