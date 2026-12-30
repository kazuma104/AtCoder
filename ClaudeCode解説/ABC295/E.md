# ABC295 E - Kth Number

[問題ページ](https://atcoder.jp/contests/abc295/tasks/abc295_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：期待値を「v 以上になる確率」の合計に直す**

## 問題の要約

1〜M の数列 A があり、0 の場所は 1〜M の数にランダムに変えられます。小さい順に並べたときの、K 番目の数の期待値を求めてください（mod 998244353）。

- N, M ≤ 2000

## 考え方

### 期待値の変形

1〜M の整数 X の期待値は、

```
E[X] = P(X ≥ 1) + P(X ≥ 2) + … + P(X ≥ M)
```

です（X = 3 なら、最初の3つの条件を満たすので3回数えられる）。

### K 番目が v 以上になる条件

K 番目の数が v 以上なのは、「v 以上の数が **N − K + 1 個以上**ある」ときです。

もともと v 以上の数が c 個あれば、0 だった z 個のうち、`N − K + 1 − c` 個以上が v 以上になればよいです。1つが v 以上になる確率は `(M − v + 1) ÷ M` なので、j 個が v 以上になる確率は、

```
C(z, j) × ((M − v + 1)/M)^j × ((v − 1)/M)^(z − j)
```

これを必要な個数以上の j について足します。v と j で多くても400万回で、numpy でまとめて計算します。

## 小さい例で確認

入力
```text
3 5 2
2 0 4
```

出力
```text
3
```

0 が 1〜5 になると、2番目は 2, 2, 3, 4, 4 で、平均 3 です。

## コード

```python
import numpy as np

N, M, K = map(int, input().split())
A = list(map(int, input().split()))
MOD = 998244353
z = A.count(0)
binom = [1]
for j in range(1, z + 1):
    binom.append(binom[-1] * (z - j + 1) % MOD * pow(j, MOD - 2, MOD) % MOD)
binom = np.array(binom, dtype=np.int64)

# power[j][x] = x^j
x = np.arange(M + 1, dtype=np.int64)
power = np.ones((z + 1, M + 1), dtype=np.int64)
for j in range(1, z + 1):
    power[j] = power[j - 1] * x % MOD

total = 0
for v in range(1, M + 1):
    need = N - K + 1 - sum(1 for a in A if a >= v)
    if need > z:
        continue
    need = max(need, 0)
    ways = binom[need:] * power[need:, M - v + 1] % MOD
    ways = ways * power[:z - need + 1, v - 1][::-1] % MOD
    total += int(ways.sum())
print(total * pow(pow(M, z, MOD), MOD - 2, MOD) % MOD)
```

計算量：O(M(N + z))

## 間違えやすいところ

- もともと v 以上の数だけで足りていれば、確率は1です（need を 0 にする）。

## 覚えておきたいこと

整数の期待値は、**「v 以上になる確率」の合計**に直すと計算しやすい。
