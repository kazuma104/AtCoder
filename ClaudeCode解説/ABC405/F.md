# ABC405 F - Chord Crossing

[問題ページ](https://atcoder.jp/contests/abc405/tasks/abc405_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：かこまれている深さの、区間の最小**

## 問題の要約

円周上の 2N 個の点の、偶数番の点を結ぶ M 本の線分があり、互いに交わりません。奇数番の2点 (C, D) を結ぶ線分と交わる本数を、Q 回答えてください。

- N ≤ 10^6、M, Q ≤ 2×10^5

## 考え方

線分 (A, B) が (C, D) と交わるのは、C と D のうち、**片方だけ**が A と B の間にあるときです。

点 x の**深さ** = 「A < x < B となる線分の本数」とします。

- C を囲む線分は `深さ(C)` 本、D を囲む線分は `深さ(D)` 本
- 両方を囲む線分は、どちらでも数えているので、2回引く

線分は交わらないので、かっこの列のように入れ子になっています。だから、両方を囲む線分の本数は、**C から D までの深さの最小**です（途中で一番浅い所でも、両方を囲む線分の中にいて、それ以外からは全部出る瞬間がある）。

```
答え = 深さ(C) + 深さ(D) − 2 × （C 〜 D の深さの最小）
```

区間の最小は、**スパーステーブル**（長さ 1, 2, 4, … の区間の最小の表）で求めます。点は 200万個ありますが、深さが変わるのは線分のはしだけなので、線分のはしの間の「すき間」だけを考えれば、40万個で済みます。numpy を使います。

## 小さい例で確認

入力
```text
4 2
2 4
6 8
3
1 3
3 7
1 5
```

出力
```text
1
2
0
```

1−3 は 2−4 と交わります。3−7 は両方と交わります。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
M = int(data[1])
A, B = data[2:2 + 2 * M:2], data[3:2 + 2 * M:2]
C, D = data[3 + 2 * M::2], data[4 + 2 * M::2]
# 線分のはしを順に並べ、depth[i] = i 個のはしを過ぎた後の深さ
ends = np.concatenate((A, B))
change = np.concatenate((np.ones(M, dtype=np.int64), -np.ones(M, dtype=np.int64)))
order = np.argsort(ends)
ends = ends[order]
depth = np.concatenate((np.zeros(1, dtype=np.int64), np.cumsum(change[order])))
l = np.searchsorted(ends, C)  # C より前にあるはしの個数
r = np.searchsorted(ends, D)
length = r - l + 1
level = np.zeros(len(depth) + 1, dtype=np.int64)
for n in range(2, len(level)):
    level[n] = level[n >> 1] + 1
best = np.zeros(len(C), dtype=np.int64)
table = depth
k = 0
while (1 << k) <= len(depth):  # 長さ 2^k の区間の最小の表を、順に作りながら答える
    q = np.flatnonzero(level[length] == k)
    best[q] = np.minimum(table[l[q]], table[r[q] - (1 << k) + 1])
    w = 1 << k
    table = np.minimum(table[:-w], table[w:]) if len(table) > w else table[:0]
    k += 1
print("\n".join(map(str, (depth[l] + depth[r] - 2 * best).tolist())))
```

計算量：O((M + Q) log M)

## 間違えやすいところ

- 深さの差だけでは、途中で一度浅くなって、また深くなる場合を見落とします。

## 覚えておきたいこと

交わらない線分は**かっこの列**。2点を分ける線分の本数は、木の距離と同じで「深さの和 − 2 × 途中の最小」。
