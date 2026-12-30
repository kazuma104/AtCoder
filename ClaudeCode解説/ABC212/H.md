# ABC212 H - Nim Counting

[問題ページ](https://atcoder.jp/contests/abc212/tasks/abc212_h) ／ [コード](./H.py) ／ [一覧へ戻る](../README.md)

**使う考え方：XORの畳み込み**

## 問題の要約

石の山が M 個（1 ≤ M ≤ N）あり、それぞれの石の数は A_1〜A_K のどれかです。普通の石取りゲーム（ニム）で、先手が勝てる始め方は何通りですか（998244353 で割った余り）。

- N ≤ 2×10^5、A_i < 2^16

## 考え方

### ニムの勝ち負け

全部の山の石の数を **XOR** して、0 でなければ先手の勝ちです。

だから、「M 個選んで XOR が 0 になる方法の数」を求め、全体から引きます。

### アダマール変換

XOR についての畳み込みは、**アダマール変換**を使うと、ただの掛け算になります。

「A に入っている数は 1、ほかは 0」という列 f を変換したものを F とします。M 個選んだときの列の変換は、F の値をそれぞれ **M 乗**したものです。M = 1〜N の合計なら、`F + F² + ... + F^N` です（等比数列の和）。

逆変換の「0 番目」は、**全部の値の平均**になります。だから、逆変換を全部計算する必要はありません。

```
XOR が 0 の方法の数 = (Σ (F + F² + … + F^N)) ÷ 2^16
```

F に出てくる値は −K 〜 K の整数なので、同じ値はまとめて計算します。

## 小さい例で確認

入力
```text
2 2
1 2
```

出力
```text
4
```

1山は (1), (2) の2通り、2山は (1,2), (2,1) の2通りです。(1,1) と (2,2) は負けです。

## コード

```python
import numpy as np
from collections import Counter

N, K = map(int, input().split())
A = list(map(int, input().split()))
MOD = 998244353
SIZE = 1 << 16

F = np.zeros(SIZE, dtype=np.int64)
F[A] = 1
width = 1
while width < SIZE:  # アダマール変換
    block = F.reshape(-1, 2, width)
    F = np.stack([block[:, 0] + block[:, 1], block[:, 0] - block[:, 1]], axis=1).reshape(-1)
    width *= 2


def series(x):
    # x + x^2 + ... + x^N
    if x == 1:
        return N
    return x * (pow(x, N, MOD) - 1) * pow(x - 1, MOD - 2, MOD) % MOD


zero = sum(series(x) * c for x, c in Counter(F.tolist()).items())
zero = zero * pow(SIZE, MOD - 2, MOD)
print((series(K) - zero) % MOD)
```

計算量：O(2^16 × 16 + K log N)

## 間違えやすいところ

- 等比数列の和の公式は、x = 1 のときに 0 で割ることになるので、別に扱います。

## 覚えておきたいこと

「XOR が決まった値になる選び方」は、**アダマール変換して累乗**。
