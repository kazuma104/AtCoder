# ABC249 Ex - Dye Color

[問題ページ](https://atcoder.jp/contests/abc249/tasks/abc249_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ポテンシャルを使った期待値**

## 問題の要約

N 個のボールに色 A_i が付いています。ボールの集合をランダムに選び、選んだボールに、1〜N から選んだ全部違う色をランダムに塗ります。全部同じ色になるまでの回数の期待値を求めてください（mod 998244353）。

- N ≤ 2000

## 考え方

### 状態に点数を付ける

それぞれの色の個数を c_1, …, c_N とします。「点数」`Σ f(c_i)` が、1回の操作で**平均してちょうど 1 減る**ような関数 f を見つければ、

```
期待値 = (最初の点数) − (最後の点数)
```

となります（**ポテンシャル法**）。最後は「1色が N 個、ほかは 0 個」です。

### f を求める

1つの色に注目し、個数が a のとき、1回後に b になる確率を `P(a→b)` とします。

「1 減る」を個数に応じて `a/N` ずつ分けると、`Σ c_i / N = 1` なのでつじつまが合います。だから、

```
Σ_b P(a→b) f(b) = f(a) − a/N
```

個数は1回で多くても 1 しか増えません（全部違う色を塗るため）。だから、この式から `f(a+1)` が、f(0)〜f(a) で順に求まります。f(0) = 0 としておきます。

### 確率

a 個のうち j 個が選ばれる確率は `C(a, j) / 2^a` です。この色が塗る色の中に入る確率は「選ばれた数 ÷ N」で、平均すると `(j + (N−a)/2) / N` です。

- 入る → 個数は `a − j + 1`
- 入らない → 個数は `a − j`

## 小さい例で確認

入力
```text
2
1 2
```

出力
```text
4
```

1回で同じ色になる確率は 1/4 です。

## コード

```python
import numpy as np

N = int(input())
A = list(map(int, input().split()))
MOD = 998244353
half = (MOD + 1) // 2
inv_n = pow(N, MOD - 2, MOD)
inv = [0, 1]
for i in range(2, N + 1):
    inv.append(MOD - MOD // i * inv[MOD % i] % MOD)

f = np.zeros(N + 2, dtype=np.int64)
row = np.array([1], dtype=np.int64)  # C(a, j)
power = 1  # 1 / 2^a
for a in range(N):
    j = np.arange(a + 1)
    choose = row * power % MOD
    # 塗る色の中に、この色が入る確率
    enter = (2 * j + N - a) % MOD * half % MOD * inv_n % MOD
    up = choose * enter % MOD  # 個数が a-j+1 になる
    stay = (choose - up) % MOD  # 個数が a-j になる
    # f(a+1) 以外を全部移す（up の j=0 が f(a+1) の係数）
    total = int((up[1:] * f[a - j[1:] + 1] % MOD).sum()) + int((stay * f[a - j] % MOD).sum())
    right = int(f[a]) - a * inv_n - total
    # up[0] = (1/2^a) × (N-a) / (2N) の逆数を掛ける
    f[a + 1] = right % MOD * pow(2, a + 1, MOD) % MOD * N % MOD * inv[N - a] % MOD
    new = np.zeros(a + 2, dtype=np.int64)
    new[:-1] += row
    new[1:] += row
    row = new % MOD
    power = power * half % MOD

count = [0] * (N + 1)
for a in A:
    count[a] += 1
print((sum(int(f[c]) for c in count[1:]) - int(f[N])) % MOD)
```

計算量：O(N²)

## 間違えやすいところ

- 全部の色の個数の組を状態にすると、とても多くなります。1色ずつに分けられるのがポテンシャル法の良い所です。

## 覚えておきたいこと

「終わるまでの回数」の期待値は、**1回で平均 1 減る点数**を作ると、差をとるだけになる。
