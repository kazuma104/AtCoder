# ABC263 Ex - Intersection 2

[問題ページ](https://atcoder.jp/contests/abc263/tasks/abc263_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：円の中で交わる弦を数える**

## 問題の要約

N 本の直線の交点（N(N−1)/2 個）のうち、原点から K 番目に近いものの、原点からの距離を求めてください。

- N ≤ 5×10^4

## 考え方

**二分探索**をします。「原点からの距離が r 以下の交点は何個か」が分かれば、K 個以上になる最小の r が答えです。

### 半径 r の円の中の交点

直線が円を通ると、円の中では**弦**（円周の2点を結ぶ線）になります。2本の弦が円の中で交わるのは、円周の上で端の点が**交互に**並ぶ（a₁, a₂, b₁, b₂ の順になる）ときです。

端の点は、角度で表します。直線までの距離を d、直線に垂直な向きの角度を θ とすると、`θ ± acos(d ÷ r)` です。

### 交互に並ぶ組を数える

弦ごとに、角度の小さい端を a、大きい端を b とし、a の小さい順に並べます。i < j のとき、

- a_j < b_i の組の数 … 端が離れていない組
- そのうち b_j < b_i の組 … j が i の中に入っている（交わらない）

だから、`(a_j < b_i の組) − (b の転倒数)` です。

転倒数は、numpy で「2つの塊を合わせながら数える」方法（マージソートと同じ考え方）を使って速く計算します。

## 小さい例で確認

入力
```text
3 2
1 0 0
0 1 0
1 1 -4
```

出力
```text
4.0
```

交点は (0,0), (4,0), (0,4) で、2番目に近いのは距離 4 です。

## コード

```python
import sys
import numpy as np


def inversions(rank):  # rank は 0 〜 n-1 の並べ替え
    n = len(rank)
    total = 0
    now = rank
    bits = max(1, (n - 1).bit_length())
    # 上のビットから順に、「上のビットが同じで、このビットが 1 → 0 の順」の組を数える
    for b in range(bits - 1, -1, -1):
        one = (now >> b) & 1
        group = now >> (b + 1)
        # 今は group ごとにまとまっている
        ones = np.cumsum(one)
        start = np.searchsorted(group, group)  # 自分のグループの始まり
        before = np.concatenate([[0], ones])[start]
        total += int(((ones - before) * (1 - one)).sum())
        now = now[np.argsort(now >> b, kind="stable")]
    return total


def main():
    data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
    N, K = int(data[0]), int(data[1])
    A, B, C = data[2:].reshape(N, 3).T.astype(float)
    length = np.sqrt(A * A + B * B)
    d = np.abs(C) / length
    sign = np.where(C > 0, -1.0, 1.0)
    theta = np.arctan2(B * sign, A * sign)  # 直線の方を向く角度

    def count(r):  # 距離 r 以下の交点の数
        use = d < r
        if use.sum() < 2:
            return 0
        half = np.arccos(d[use] / r)
        t = theta[use]
        p = (t - half) % (2 * np.pi)
        q = (t + half) % (2 * np.pi)
        a, b = np.minimum(p, q), np.maximum(p, q)
        order = np.argsort(a)
        a, b = a[order], b[order]
        n = len(a)
        overlap = int((np.searchsorted(a, b) - np.arange(1, n + 1)).sum())
        rank = np.empty(n, dtype=np.int64)
        rank[np.argsort(b)] = np.arange(n)
        return overlap - inversions(rank)

    low, high = 0.0, 4e6
    for _ in range(50):
        middle = (low + high) / 2
        if count(middle) >= K:
            high = middle
        else:
            low = middle
    print(high)


main()
```

計算量：O(N log N × 二分探索の回数)

## 間違えやすいところ

- 円に届かない直線（d ≥ r）は、数えません。

## 覚えておきたいこと

「円の中の交点の数」は、**弦の端が交互に並ぶ組の数**。K 番目は二分探索。
