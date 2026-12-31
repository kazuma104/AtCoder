# ABC251 G - Intersection of Polygons

[問題ページ](https://atcoder.jp/contests/abc251/tasks/abc251_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：辺ごとに、一番厳しい条件だけ残す**

## 問題の要約

凸 N 角形 P を、M 通りに平行移動します。Q 個の点それぞれが、M 個の多角形の全部に入っているか判定してください。

- N ≤ 50、M, Q ≤ 2×10^5

## 考え方

### 点が凸多角形に入る条件

反時計回りの凸多角形では、点が中にある ⇔ 全部の辺について、点が**辺の左側**にある。これは外積で調べられます。辺の方向を d、辺の始点を p、点を a とすると、

```
外積(d, a − p) ≥ 0
```

### 平行移動しても辺の方向は同じ

多角形が (u, v) だけ動くと、始点が p + u になるだけです。式を分けると、

```
外積(d, a) ≥ 外積(d, p) + 外積(d, u_i)
```

これが全部の i で成り立つには、`外積(d, u_i)` の**最大値**に対してだけ成り立てばよいです。

辺は 50 本なので、辺ごとに M 個の最大値を求め、Q 個の点を調べます。合計 `50 × 40万` = 2000万回で、numpy ですぐ終わります。

## 小さい例で確認

入力
```text
3
0 0
2 0
0 2
2
0 0
1 0
2
1 0
0 1
```

出力
```text
Yes
No
```

(0,1) は、右に 1 動いた三角形の外です。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N = int(data[0])
P = data[1:1 + 2 * N].reshape(-1, 2)
pos = 1 + 2 * N
M = int(data[pos])
U = data[pos + 1:pos + 1 + 2 * M].reshape(-1, 2)
pos += 1 + 2 * M
A = data[pos + 1:].reshape(-1, 2)

inside = np.ones(len(A), dtype=bool)
for i in range(N):
    p = P[i]
    dx, dy = P[(i + 1) % N] - p
    # 外積(d, x) = dx * x[1] - dy * x[0]
    need = dx * p[1] - dy * p[0] + (dx * U[:, 1] - dy * U[:, 0]).max()
    inside &= dx * A[:, 1] - dy * A[:, 0] >= need
print("\n".join("Yes" if x else "No" for x in inside.tolist()))
```

計算量：O(N(M + Q))

## 間違えやすいところ

- 境目の上も「入っている」なので、`>` ではなく `>=` です。

## 覚えておきたいこと

「全部の条件を満たす」は、**一番厳しい条件（最大値）だけ**を調べる。
