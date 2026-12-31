# ABC384 F - Double Sum 2

[問題ページ](https://atcoder.jp/contests/abc384/tasks/abc384_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2^k で割り切れる組の合計の差を取る**

## 問題の要約

`f(x)` = x を、偶数の間 2 で割り続けた結果、とします。`Σ_{i ≤ j} f(A_i + A_j)` を求めてください。

- N ≤ 2×10^5、A_i ≤ 10^7

## 考え方

`x` が 2 でちょうど k 回割れるなら、`f(x) = x ÷ 2^k` です。そこで、割れる回数ごとに分けて考えます。

`S_k` = `2^k` で割り切れる組 (i ≤ j) の、`A_i + A_j` の合計

とすると、ちょうど k 回割れる組の合計は `S_k − S_{k+1}` です。だから、答えは

```
Σ_k (S_k − S_{k+1}) ÷ 2^k
```

です。

S_k を求めるには、A を 2^k で割った余りを見ます。足して 2^k の倍数になる相手は、余りが `(−r) mod 2^k` のものです。余りを並べ替えておいて、`searchsorted` で相手の個数を数えます。

全部の i, j について求めた合計（同じ組を2回数える）に、i = j の分をもう1回足して、2 で割れば S_k です。

和は 2×10^7 < 2^25 なので、k は 25 まで調べます。

## 小さい例で確認

入力
```text
2
4 8
```

出力
```text
5
```

f(8) + f(12) + f(16) = 1 + 3 + 1 = 5 です。

## コード

```python
import numpy as np

N = int(input())
A = np.array(input().split(), dtype=np.int64)


def pair_sum(k):
    m = 1 << k
    r = A % m
    order = np.sort(r)
    partner = -r % m
    count = np.searchsorted(order, partner, side="right") - np.searchsorted(order, partner)
    twice = 2 * int((A * count).sum())  # (i, j) と (j, i) の両方を数えたもの
    same = 2 * int(A[2 * A % m == 0].sum())
    return (twice + same) // 2


S = [pair_sum(k) for k in range(27)]
print(sum((S[k] - S[k + 1]) >> k for k in range(26)))
```

計算量：O(N log N × 25)

## 間違えやすいところ

- i = j の組も、数に入ります。

## 覚えておきたいこと

「ちょうど k 回割れる」は、**「k 回以上」−「k+1 回以上」**で求める。
