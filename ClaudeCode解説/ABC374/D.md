# ABC374 D - Laser Marking

[問題ページ](https://atcoder.jp/contests/abc374/tasks/abc374_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：線を描く順番と向きを全部試す**

## 問題の要約

N 本の線分を印字します。レーザーは (0, 0) から始まり、照射しない移動は速さ S、線分を描く移動は速さ T です。全部描き終わる最短の時間を求めてください。

- N ≤ 6

## 考え方

決めることは、「描く順番」と「それぞれの線分を、どちらの端から描くか」です。

- 順番：`6!` = 720 通り
- 向き：`2^6` = 64 通り

合わせて 46080 通りなので、全部試せます。

描く時間の合計は、どの順番でも同じです。照射しない移動の合計だけを、最小にします。

## 小さい例で確認

入力
```text
2 2 1
0 0 2 0
0 3 2 3
```

出力
```text
5.5
```

2 + 3/2 + 2 = 5.5 秒です。

## コード

```python
from itertools import permutations, product
from math import dist

N, S, T = map(int, input().split())
lines = []
for _ in range(N):
    a, b, c, d = map(int, input().split())
    lines.append(((a, b), (c, d)))
draw = sum(dist(p, q) for p, q in lines) / T
best = float("inf")
for order in permutations(lines):
    for flips in product((0, 1), repeat=N):
        now = (0, 0)
        move = 0
        for line, f in zip(order, flips):
            move += dist(now, line[f])
            now = line[1 - f]
        best = min(best, move)
print(best / S + draw)
```

計算量：O(N! × 2^N × N)

## 間違えやすいところ

- 描き始めた端の反対側が、次の移動の始まりになります。

## 覚えておきたいこと

順番と向きを決める問題は、少なければ**両方を全部試す**。
