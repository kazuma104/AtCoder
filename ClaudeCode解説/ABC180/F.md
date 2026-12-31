# ABC180 F - Unbranched

[問題ページ](https://atcoder.jp/contests/abc180/tasks/abc180_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：次数2以下は道か輪**

## 問題の要約

番号の付いた N 頂点・M 辺のグラフ（自分に戻る辺はなし。同じ2頂点を結ぶ辺が2本あってもよい）で、全部の頂点の次数が2以下、一番大きい連結成分の大きさがちょうど L のものを数え、10^9+7 で割った余りを求めてください。

- N ≤ 300

## 考え方

### 成分の形

次数が2以下なので、つながった成分は**道**か**輪**のどちらかです。k 個の決まった頂点で作る方法の数は、

- 道（辺は k−1 本）：k = 1 なら1通り、k ≥ 2 なら `k! ÷ 2` 通り（逆向きは同じ）
- 輪（辺は k 本）：k = 2 なら1通り（同じ2頂点を2本の辺で結ぶ）、k ≥ 3 なら `(k−1)! ÷ 2` 通り

### ちょうど L

「一番大きい成分が L 以下」の数を g(L) とすると、答えは `g(L) − g(L−1)` です。

### DP

`dp[n][m]` を「n 頂点、m 辺で、成分が全部 L 以下のグラフの数」とします。残りの頂点の中で**番号が一番小さいもの**を含む成分を決めます。大きさを k とすると、仲間は残り n−1 個から k−1 個選ぶので、

```
dp[n][m] += C(n−1, k−1) × (作り方の数) × dp[n−k][m − 辺の数]
```

3重ループなので、辺の数の部分を numpy でまとめて計算します。

## 小さい例で確認

入力
```text
3 2 3
```

出力
```text
3
```

3頂点の道は3通りです。

## コード

```python
import numpy as np

N, M, L = map(int, input().split())
MOD = 10**9 + 7

comb = [[1] * (N + 1) for _ in range(N + 1)]
for i in range(1, N + 1):
    for j in range(1, i):
        comb[i][j] = (comb[i - 1][j - 1] + comb[i - 1][j]) % MOD

path = [0, 1]  # k 個の頂点で道を作る方法の数
factorial = 1
cycle = [0, 0]
for k in range(2, N + 1):
    # この時点の factorial は (k-1)!
    half = factorial * pow(2, MOD - 2, MOD) % MOD
    cycle.append(half if k >= 3 else 1)
    path.append(half * k % MOD)
    factorial = factorial * k % MOD


def count(limit):
    # 成分の大きさが全部 limit 以下のグラフの数
    dp = np.zeros((N + 1, M + 1), dtype=np.int64)
    dp[0, 0] = 1
    for n in range(1, N + 1):
        for k in range(1, min(n, limit) + 1):
            c = comb[n - 1][k - 1]
            before = dp[n - k]
            if k - 1 <= M:
                dp[n, k - 1:] += before[:M + 2 - k] * (c * path[k] % MOD) % MOD
            if k >= 2 and k <= M:
                dp[n, k:] += before[:M + 1 - k] * (c * cycle[k] % MOD) % MOD
        dp[n] %= MOD
    return int(dp[N, M])


print((count(L) - count(L - 1)) % MOD)
```

計算量：O(N² × M)

## 間違えやすいところ

- 頂点が2個の輪（二重の辺）を忘れやすいです。これは `(k−1)! ÷ 2` の式に合わないので、1通りとして特別に扱います。
- 一番小さい頂点を固定しないと、同じグラフを何度も数えてしまいます。

## 覚えておきたいこと

ラベル付きのグループ分けは、**一番小さい番号を含むグループから**決める。
