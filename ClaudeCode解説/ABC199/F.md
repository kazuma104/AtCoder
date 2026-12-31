# ABC199 F - Graph Smoothing

[問題ページ](https://atcoder.jp/contests/abc199/tasks/abc199_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：期待値の変化は行列**

## 問題の要約

グラフの頂点に数が書かれています。毎回、辺をランダムに1本選び、両端の数を平均に置き換えます。K 回後の、それぞれの頂点の数の期待値を求めてください（mod 10^9+7）。

- N ≤ 100、K ≤ 10^9

## 考え方

### 1回の操作

頂点 i の次数（つながっている辺の数）を d とします。辺が選ばれる確率は、それぞれ `1/M` です。

- 頂点 i の辺が選ばれない → そのまま
- 辺 (i, j) が選ばれる → `(A_i + A_j) ÷ 2`

期待値は

```
新しい A_i = (1 − d/(2M)) × A_i + (隣の A_j の合計) ÷ (2M)
```

となります。

### 行列で表す

新しい値は、今の値の「掛け算と足し算」だけで書けるので、**行列**で表せます。K 回の操作は、行列を K 回掛けることと同じです。

行列の K 乗は、**繰り返し2乗法**で、約30回の掛け算で計算できます。

numpy の掛け算があふれないように、数を上と下に分けて計算します。

## 小さい例で確認

入力
```text
2 1 1
3 5
1 2
```

出力
```text
4
4
```

1本しかないので、必ず平均の4になります。

## コード

```python
import numpy as np

MOD = 10**9 + 7


def multiply(X, Y):
    # X を上と下に分けて、あふれないように掛ける
    high, low = X >> 15, X & 32767
    return ((high @ Y % MOD << 15) + low @ Y) % MOD


N, M, K = map(int, input().split())
A = np.array(input().split(), dtype=np.int64).reshape(-1, 1)
half = pow(2 * M, MOD - 2, MOD)  # 1 / (2M)
T = np.eye(N, dtype=np.int64)
for _ in range(M):
    x, y = map(int, input().split())
    x -= 1
    y -= 1
    T[x, y] += half
    T[y, x] += half
    T[x, x] -= half
    T[y, y] -= half
T %= MOD

while K > 0:
    if K % 2 == 1:
        A = multiply(T, A)
    T = multiply(T, T)
    K //= 2
for a in A.flatten().tolist():
    print(a % MOD)
```

計算量：O(N³ log K)

## 間違えやすいところ

- 10^9 くらいの数同士を掛けて100個足すと、64ビットの整数からあふれます。

## 覚えておきたいこと

期待値が前の値の**足し算と定数倍**だけで書けるなら、行列の累乗。
