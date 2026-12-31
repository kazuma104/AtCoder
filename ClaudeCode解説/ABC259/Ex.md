# ABC259 Ex - Yet Another Path Counting

[問題ページ](https://atcoder.jp/contests/abc259/tasks/abc259_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：個数が少ない数と多い数で、数え方を変える**

## 問題の要約

N×N のマスに数が書かれています。右か下に進む道で、始点と終点の数が同じものは何通りですか（998244353 で割った余り）。

- N ≤ 400

## 考え方

数え方は2つあります。

### 方法1：組を全部調べる

同じ数のマスの組 (始点, 終点) について、道の数は `C(縦の差 + 横の差, 縦の差)` です。同じ数のマスが c 個なら、`c²` に比例する計算です。

### 方法2：DP

1つの数について、その数のマス全部から同時に始める DP をすると、`N²` の計算で済みます。

### 使い分け

個数が N 以下の数は方法1、N より多い数は方法2にします。N より多い数は、`N² ÷ N = N` 種類より少ないので、どちらも合計 `N³` = 6400万回くらいになります（**平方分割**の考え方）。

numpy でまとめて計算します。

- 方法1：マスを「数、行、列」の順に並べ、「k 個後ろが同じ数の組」を k = 1, 2, … について一度に計算
- 方法2：多い数を全部並べて、1行ずつ DP。横に進む分は累積和

## 小さい例で確認

入力
```text
2
1 2
1 1
```

出力
```text
8
```

1マスだけの道が4通り、左上→左下が1通り、左上→右下が2通り、左下→右下が1通りです。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.read().split(), dtype=np.int64)
N = int(data[0])
A = data[1:]
MOD = 998244353

fact = [1] * (2 * N)
for i in range(1, 2 * N):
    fact[i] = fact[i - 1] * i % MOD
inv = np.array([pow(f, MOD - 2, MOD) for f in fact], dtype=np.int64)
fact = np.array(fact, dtype=np.int64)

count = np.bincount(A, minlength=N * N + 1)
ans = 0

# 方法 1：個数が N 以下の数
small = np.nonzero(count[A] <= N)[0]
order = small[np.argsort(A[small], kind="stable")]
value = A[order]
row, col = order // N, order % N
ans += len(order)  # 1 マスだけの道
pair = np.arange(len(order))
for k in range(1, N):
    pair = pair[pair + k < len(order)]
    pair = pair[value[pair] == value[pair + k]]  # k 個後ろも同じ数
    if len(pair) == 0:
        break
    dx = row[pair + k] - row[pair]
    dy = col[pair + k] - col[pair]
    ok = dy >= 0
    dx, dy = dx[ok], dy[ok]
    ways = fact[dx + dy] * inv[dx] % MOD * inv[dy] % MOD
    ans += int(ways.sum())

# 方法 2：個数が N より多い数
large = np.nonzero(count > N)[0]
if len(large):
    grid = A.reshape(N, N)
    dp = np.zeros((len(large), N), dtype=np.int64)
    for i in range(N):
        here = grid[i] == large[:, None]  # この数のマスか
        dp = np.cumsum(dp + here, axis=1) % MOD
        ans += int(dp[here].sum())
print(ans % MOD)
```

計算量：O(N³)

## 間違えやすいところ

- 1マスだけの道（始点 = 終点）も数えます。

## 覚えておきたいこと

グループごとの計算は、**小さいグループは c²、大きいグループは全体の DP** と使い分ける。
