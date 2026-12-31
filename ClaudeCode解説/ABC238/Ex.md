# ABC238 Ex - Removing People

[問題ページ](https://atcoder.jp/contests/abc238/tasks/abc238_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最後に除かれる人で分ける**

## 問題の要約

N 人が円に並び、それぞれ左か右を向いています。残っている人からランダムに1人を選び、その人の向いている方で一番近い人を除きます。コストは2人の距離です。1人になるまでの合計コストの期待値を求めてください（mod 998244353）。

- N ≤ 300

## 考え方

### 期待値を「全部の場合の合計」に

残りが m 人のとき、m 通りから同じ確率で選びます。だから、選び方の列は全部で `N × (N−1) × ... × 2 = N!` 通りあり、どれも同じ確率です。コストの合計を全部の列について足し、N! で割ればよいです。

### 区間 DP

2人 l と r が残っていて、間の人だけを全部除く場合を考えます。間の人の中で**最後に除かれる人** k を決めると、

- k より左の人と右の人は、関係なく除かれる
- 最後に k を除くのは、右を向いている l（コスト k−l）か、左を向いている r（コスト r−k）

区間ごとに、

- `W[l][r]` = 除き方の数
- `C[l][r]` = コストの合計

を求めます。左右の順番の混ぜ方は、`÷ (人数)!` した値を使えば、`÷ (間の人数)` を掛けるだけで済みます。

### 円の扱い

最後に残る人 i を決めて、そこで円を切り、`l = i, r = i + N` の区間と考えます。文字列を2回つなげておけば、全部の i を同じ表で計算できます。

## 小さい例で確認

入力
```text
2
LR
```

出力
```text
1
```

2人なので、どちらを選んでもコストは1です。

## コード

```python
import numpy as np

N = int(input())
S = input() * 2
MOD = 998244353
SIZE = 2 * N
right = np.array([1 if c == "R" else 0 for c in S], dtype=np.int64)
left = 1 - right
inv = [0, 1] + [pow(i, MOD - 2, MOD) for i in range(2, N + 1)]

# W[d][l] = 区間 (l, l+d) の除き方の数 ÷ (間の人数)!
W = [None] * (N + 1)
C = [None] * (N + 1)
W[1] = np.ones(SIZE, dtype=np.int64)
C[1] = np.zeros(SIZE, dtype=np.int64)
for d in range(2, N + 1):
    n = SIZE - d
    a = right[:n]  # 左の人が右を向いている
    b = left[d:]  # 右の人が左を向いている
    ways = np.zeros(n, dtype=np.int64)
    weighted = np.zeros(n, dtype=np.int64)  # (k - l) を掛けた合計
    cost = np.zeros(n, dtype=np.int64)
    for x in range(1, d):  # k = l + x
        w1, w2 = W[x][:n], W[d - x][x:x + n]
        w = w1 * w2 % MOD
        ways += w
        weighted += w * x
        cost += (C[x][:n] * w2 + w1 * C[d - x][x:x + n]) % MOD
    ways %= MOD
    weighted %= MOD
    # 最後に k を除くコスト：左の人なら k-l、右の人なら r-k
    last = a * weighted + b * (ways * d - weighted)
    W[d] = (a + b) * ways % MOD * inv[d - 1] % MOD
    C[d] = ((a + b) * (cost % MOD) + last) % MOD * inv[d - 1] % MOD
print(int(C[N][:N].sum() % MOD) * inv[N] % MOD)
```

計算量：O(N³)

## 間違えやすいところ

- 最後の1人 i は、円を1周した両端に立っていると考えます（どちらを向いていても、ちょうど片方の端の役になる）。

## 覚えておきたいこと

「順番に消していく」問題は、**最後に消えるもの**を決めると、左右が独立になる。
