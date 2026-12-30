# ABC418 E - Trapezium

[問題ページ](https://atcoder.jp/contests/abc418/tasks/abc418_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：平行な組を数え、平行四辺形を1回引く**

## 問題の要約

平面上の N 個の点（どの3点も一直線上にない）から4点を選び、台形（平行四辺形も含む）になる選び方の個数を求めてください。

- N ≤ 2000

## 考え方

2点を結ぶ線分は、約 200万本です。**向きが同じ（平行な）線分2本**を選ぶと、それを平行な2辺とする台形ができます。どの3点も一直線上にないので、平行な2本が同じ直線の上にあることや、点を共有することはありません。

向きごとに本数 c を数え、`c (c − 1)/2` を足します。

### 平行四辺形

平行四辺形は、平行な辺の組が2つあるので、2回数えています。だから、1回引きます。

平行四辺形は、2本の**対角線の真ん中が同じ**です。真ん中が同じ線分の組を数えれば、平行四辺形の個数になります。

numpy で、全部の線分の向き（最大公約数で割って、符号をそろえる）と真ん中を計算し、並べて数えます。

## 小さい例で確認

入力
```text
5
0 0
4 0
3 2
1 2
2 5
```

出力
```text
1
```

(0,0)-(4,0) と (1,2)-(3,2) が平行です。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
X, Y = data[1::2], data[2::2]
i, j = np.triu_indices(len(X), 1)
dx, dy = X[i] - X[j], Y[i] - Y[j]
g = np.gcd(dx, dy)
g[(dx < 0) | ((dx == 0) & (dy < 0))] *= -1  # 向きの符号をそろえる
W = 10**8


def pairs(key):  # 同じ値の組の個数
    key.sort()
    edge = np.flatnonzero(np.concatenate(([True], key[1:] != key[:-1], [True])))
    c = np.diff(edge)
    return int((c * (c - 1) // 2).sum())


ans = pairs(dx // g * W + dy // g)
ans -= pairs((X[i] + X[j]) * W + Y[i] + Y[j])
print(ans)
```

計算量：O(N² log N)

## 間違えやすいところ

- 向きは (dx, dy) と (−dx, −dy) を同じものとして扱います。

## 覚えておきたいこと

台形は**平行な辺の組**で数え、平行四辺形の数えすぎは**対角線の真ん中**で数えて引く。
