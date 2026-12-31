# ABC409 F - Connecting Points

[問題ページ](https://atcoder.jp/contests/abc409/tasks/abc409_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：つながった部分同士の距離の表を持つ**

## 問題の要約

平面上に点があります。「点を加える」「一番近い、つながっていない部分同士（同じ距離のものは全部）をつなぎ、その距離を答える（1つなら −1）」「2点がつながっているか答える」を Q 回行ってください。距離はマンハッタン距離です。

- N, Q ≤ 1500

## 考え方

点は全部で 3000 個以下です。**つながった部分同士の距離の表** `D[a][b]` を持ちます。それとは別に、部分 a ごとに、一番近い相手までの距離 `near[a]` を持っておけば、全体の最小は `near` の最小で、すぐに分かります。

### 部分 a と b をつなぐ

新しい部分からほかの部分 c までの距離は、`min(D[a][c], D[b][c])` です。a の行と列をこの値に直し、b は消します。c から見た「一番近い距離」は変わりません。

### 点を加える

全部の点までの距離を計算し、部分ごとに最小を取って、新しい行と列にします。

どちらも、配列 1〜数本分の計算なので、numpy なら 1 回に数十マイクロ秒です。「同じ距離のものを全部」は、最小が k である間、つなぐのをくり返します。

## 小さい例で確認

入力
```text
3 5
0 0
3 0
4 4
2
1 4 5
3 1 2
2
2
```

出力
```text
3
Yes
1
5
```

(4, 4) と (4, 5) が 1、(3, 0) と (4, 4) が 5 です。

## コード

```python
import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    size = N + Q
    INF = 1 << 60
    X = np.zeros(size, dtype=np.int64)
    Y = np.zeros(size, dtype=np.int64)
    X[:N] = data[2:2 + 2 * N:2]
    Y[:N] = data[3:2 + 2 * N:2]
    D = np.full((size, size), INF, dtype=np.int64)
    D[:N, :N] = abs(X[:N, None] - X[:N]) + abs(Y[:N, None] - Y[:N])
    D[np.arange(N), np.arange(N)] = INF
    near = np.full(size, INF, dtype=np.int64)
    near[:N] = D[:N, :N].min(axis=1)
    label = np.arange(size)  # 点 -> 部分の番号
    n = N
    groups = N
    p = 2 + 2 * N
    out = []
    for _ in range(Q):
        kind = data[p]
        if kind == 1:
            X[n], Y[n] = data[p + 1], data[p + 2]
            p += 3
            d = abs(X[:n] - X[n]) + abs(Y[:n] - Y[n])
            row = np.full(size, INF, dtype=np.int64)
            np.minimum.at(row, label[:n], d)
            D[n] = row
            D[:, n] = row
            near = np.minimum(near, row)
            near[n] = row.min()
            n += 1
            groups += 1
        elif kind == 2:
            p += 1
            if groups == 1:
                out.append(-1)
                continue
            k = int(near.min())
            while groups > 1:
                a = int(near.argmin())
                if near[a] != k:
                    break
                b = int(D[a].argmin())
                row = np.minimum(D[a], D[b])
                row[a] = row[b] = INF
                D[a] = row
                D[:, a] = row
                D[b] = INF
                D[:, b] = INF
                near[a] = row.min()
                near[b] = INF
                label[label == b] = a
                groups -= 1
            out.append(k)
        else:
            u, v = data[p + 1] - 1, data[p + 2] - 1
            p += 3
            out.append("Yes" if label[u] == label[v] else "No")
    print("\n".join(map(str, out)))


main()
```

計算量：O((N + Q)²)

## 間違えやすいところ

- 毎回、表の全部から最小を探すと、`1500 × 3000²` で間に合いません。

## 覚えておきたいこと

「一番近い部分同士をつなぐ」は、**部分同士の距離の表と、行ごとの最小**を持つ。
