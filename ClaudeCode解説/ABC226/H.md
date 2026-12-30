# ABC226 H - Random Kth Max

[問題ページ](https://atcoder.jp/contests/abc226/tasks/abc226_h) ／ [コード](./H.py) ／ [一覧へ戻る](../README.md)

**使う考え方：長さ1の区間に分ける**

## 問題の要約

X_i は [L_i, R_i] の中の、一様にランダムな実数です。N 個のうち、大きい方から K 番目の値の期待値を求めてください（mod 998244353）。

- N ≤ 50、0 ≤ L_i < R_i ≤ 100

## 考え方

### 長さ1の区間に分ける

K 番目の値が、区間 [t, t+1] に入る場合を、t = 0〜99 のそれぞれについて考えます。

それぞれの X_i は、

- [t, t+1] より**上**にある確率
- [t, t+1] の**中**にある確率
- **下**にある確率

が簡単に計算できます。`dp[i][j]` = 「上に i 個、中に j 個ある確率」を、1個ずつ加えて求めます。

### 中にあるときの期待値

上に i 個、中に j 個あり、`i < K ≤ i + j` なら、K 番目は中の「大きい方から K−i 番目」です。

中の j 個は、[t, t+1] の中で一様です。j 個の点は区間を平均で j+1 等分するので、大きい方から m 番目の期待値は `t + 1 − m ÷ (j+1)` です。

これに確率を掛けて、全部足します。

## 小さい例で確認

入力
```text
2 2
0 2
1 2
```

出力
```text
415935148
```

小さい方の期待値は 11/12 です。1つ目が [0,1] なら平均 1/2、[1,2] なら平均 4/3 で、その平均です。

## コード

```python
import numpy as np

N, K = map(int, input().split())
X = [tuple(map(int, input().split())) for _ in range(N)]
MOD = 998244353
inv = [0] + [pow(i, MOD - 2, MOD) for i in range(1, 102)]

ans = 0
for t in range(100):
    # dp[i][j] = 上に i 個、中に j 個ある確率
    dp = np.zeros((N + 2, N + 2), dtype=np.int64)
    dp[0, 0] = 1
    for L, R in X:
        p = inv[R - L]
        inside = p if L <= t < R else 0
        above = min(R - L, max(0, R - t - 1)) * p % MOD
        below = min(R - L, max(0, t - L)) * p % MOD
        new = dp * below % MOD
        new[1:] += dp[:-1] * above % MOD
        new[:, 1:] += dp[:, :-1] * inside % MOD
        dp = new % MOD
    for i in range(K):
        for j in range(K - i, N - i + 1):
            m = K - i  # 中で、大きい方から m 番目
            value = t + 1 - m * inv[j + 1]
            ans += int(dp[i, j]) * value
print(ans % MOD)
```

計算量：O(100 × N³)

## 間違えやすいところ

- ちょうど境目の値になる確率は 0 なので、気にしなくて大丈夫です。

## 覚えておきたいこと

一様な j 個の点の m 番目の期待値は **m/(j+1)**。範囲がばらばらなら、**同じ長さの区間に分ける**。
