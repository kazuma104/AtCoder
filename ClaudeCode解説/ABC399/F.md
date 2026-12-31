# ABC399 F - Range Power Sum

[問題ページ](https://atcoder.jp/contests/abc399/tasks/abc399_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：累積和の差の K 乗を、二項定理で開く**

## 問題の要約

数列 A の全部の区間について、（区間の合計）^K を足してください（998244353 で割った余り）。

- N ≤ 2×10^5、K ≤ 10

## 考え方

累積和を P とすると、区間の合計は `P_r − P_l`（l < r）です。**二項定理**で開くと、

```
(P_r − P_l)^K = Σ_j C(K, j) × P_r^{K−j} × (−1)^j × P_l^j
```

だから、j ごとに、「今までの `P_l^j` の合計」を持っておけば、r ごとの計算は K + 1 回で済みます。

numpy を使えば、`P^j` の配列の累積和を取って、まとめて計算できます。

## 小さい例で確認

入力
```text
3 2
3 1 2
```

出力
```text
75
```

9 + 1 + 4 + 16 + 9 + 36 = 75 です。

## コード

```python
from math import comb
import numpy as np

MOD = 998244353
N, K = map(int, input().split())
A = np.array(input().split(), dtype=np.int64)
P = np.zeros(N + 1, dtype=np.int64)
P[1:] = np.cumsum(A) % MOD
powers = [np.ones(N + 1, dtype=np.int64)]
for _ in range(K):
    powers.append(powers[-1] * P % MOD)
ans = 0
for j in range(K + 1):
    before = np.cumsum(powers[j])[:-1] % MOD  # l = 0 〜 r-1 の P_l^j の合計
    s = int((powers[K - j][1:] * before % MOD).sum()) % MOD
    ans += comb(K, j) * (-1) ** j * s
print(ans % MOD)
```

計算量：O(NK)

## 間違えやすいところ

- 累積和の途中の合計が大きくなりすぎないか確認します（2×10^5 × 10^9 = 2×10^14 なので大丈夫）。

## 覚えておきたいこと

区間の合計の K 乗は、**累積和の差を二項定理で開いて**、l の部分の合計を持つ。
