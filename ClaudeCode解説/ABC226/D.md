# ABC226 D - Teleportation

[問題ページ](https://atcoder.jp/contests/abc226/tasks/abc226_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：向きをそろえて数える**

## 問題の要約

N 個の街があります。魔法 (a, b) を使うと (+a, +b) だけ動けます。どの街の組 (i, j) でも、1種類の魔法だけを繰り返して i から j へ行けるようにするには、最低何種類必要ですか。

- N ≤ 500

## 考え方

街 i から j への動きを (dx, dy) とします。同じ魔法を何回か使って行くので、魔法は (dx, dy) と同じ向きです。

一番多くの組に使えるのは、**一番短い整数の動き**です。dx と dy を**最大公約数**で割れば求まります。

全部の組について、この「一番短い動き」を集合（set）に入れ、種類を数えます。

## 小さい例で確認

入力
```text
3
0 0
1 1
3 3
```

出力
```text
2
```

(1,1) と (−1,−1) の2種類です。

## コード

```python
from math import gcd

N = int(input())
towns = [tuple(map(int, input().split())) for _ in range(N)]
magic = set()
for x1, y1 in towns:
    for x2, y2 in towns:
        if (x1, y1) != (x2, y2):
            dx, dy = x2 - x1, y2 - y1
            g = gcd(dx, dy)
            magic.add((dx // g, dy // g))
print(len(magic))
```

計算量：O(N² log(座標))

## 間違えやすいところ

- 行きと帰りは、別の魔法になります。

## 覚えておきたいこと

「向き」が同じかどうかは、**最大公約数で割って**そろえる。
