# ABC297 F - Minimum Bounding Box 2

[問題ページ](https://atcoder.jp/contests/abc297/tasks/abc297_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：4つの辺に触れるように選ぶ**

## 問題の要約

H×W のマスから K 個をランダムに選び、全部を含む最小の長方形の、マスの個数を点数とします。点数の期待値を求めてください（mod 998244353）。

- H, W ≤ 1000

## 考え方

最小の長方形の大きさが h×w になる選び方を数えます。

長方形の置き場所は `(H − h + 1) × (W − w + 1)` 通りです。その中で、K 個の選び方のうち、「上の辺、下の辺、左の辺、右の辺の**全部に触れている**」ものを数えます。

### 包除原理

「上の行を使わない」ものなどを引いていきます。h×w から K 個を選ぶ方法を `f(h, w) = C(h w, K)` とすると、

- 上下の両方に触れる：`f(h, w) − 2 f(h−1, w) + f(h−2, w)`

左右も同じように考えて、組み合わせると、

```
Σ （係数 1, −2, 1） × （係数 1, −2, 1） × f(h − a, w − b)    a, b = 0, 1, 2
```

となります。h が 1 のときなど、行が足りなくなったら 0 個のマスと考えます（K ≥ 1 なので 0 通り）。

h と w の全部（100万通り）について9つの項を足すので、numpy でまとめて計算します。

## 小さい例で確認

入力
```text
2 2 2
```

出力
```text
665496238
```

隣同士が4通りで2点、斜めが2通りで4点。平均は 16/6 = 8/3 です。

## コード

```python
import numpy as np

H, W, K = map(int, input().split())
MOD = 998244353
total = H * W
# C(n, K) を n = 0 〜 HW について求める
comb = [0] * (total + 1)
comb[K] = 1
inv = [0, 1] + [0] * total
for i in range(2, total + 1):
    inv[i] = MOD - MOD // i * inv[MOD % i] % MOD
for n in range(K + 1, total + 1):
    comb[n] = comb[n - 1] * n % MOD * inv[n - K] % MOD
all_ways = comb[total]
comb = np.array(comb, dtype=np.int64)

h = np.arange(1, H + 1)
w = np.arange(1, W + 1)
ways = np.zeros((H, W), dtype=np.int64)
for a, p in enumerate((1, -2, 1)):
    for b, q in enumerate((1, -2, 1)):
        area = np.outer(np.maximum(h - a, 0), np.maximum(w - b, 0))
        ways += p * q * comb[area]
ways %= MOD
places = np.outer(H - h + 1, W - w + 1)
score = np.outer(h, w)
ans = int((ways * places % MOD * score % MOD).sum() % MOD)
print(ans * pow(all_ways, MOD - 2, MOD) % MOD)
```

計算量：O(HW)

## 間違えやすいところ

- 「上下左右の全部に触れる」は、1つずつ引くだけでは引きすぎます。2つとも触れないものを足しもどします。

## 覚えておきたいこと

「端に必ず触れる」条件は、**触れないものを引く包除原理**で数える。
