# ABC392 G - Fine Triplets

[問題ページ](https://atcoder.jp/contests/abc392/tasks/abc392_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：真ん中の2倍が、両はしの和**

## 問題の要約

整数の集合 S から、A < B < C で `B − A = C − B` となる組 (A, B, C) は何個ありますか。

- N ≤ 10^6、S_i ≤ 10^6

## 考え方

条件は `A + C = 2B` です。だから、B ごとに、「足して 2B になる組 (A, C)」の個数が分かればよいです。

「S に x があれば 1、なければ 0」という数列を f とすると、足して s になる組の個数は

```
g[s] = Σ_{a + c = s} f[a] × f[c]
```

で、これは f と f の**畳み込み**です。FFT を使うと O(L log L) で全部の s について求まります。

`g[2B]` には、(A, C) と (C, A) の両方と、A = C = B の1つが入っています。だから、`(g[2B] − 1) ÷ 2` が、B を真ん中とする組の数です。

## 小さい例で確認

入力
```text
5
8 3 1 5 2
```

出力
```text
3
```

(1,2,3), (1,3,5), (2,5,8) です。

## コード

```python
import numpy as np

N = int(input())
S = np.array(input().split(), dtype=np.int64)
L = 10**6 + 1
f = np.zeros(L)
f[S] = 1
size = 1 << 21  # 2 * 10^6 より大きい
F = np.fft.rfft(f, size)
g = np.rint(np.fft.irfft(F * F, size)).astype(np.int64)
print(int(((g[2 * S] - 1) // 2).sum()))
```

計算量：O(L log L)（L = 10^6）

## 間違えやすいところ

- FFT の結果は小数なので、四捨五入して整数にもどします。

## 覚えておきたいこと

「足して s になる組の数」は、**畳み込み（FFT）**で全部まとめて求める。
