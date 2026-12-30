# ABC283 G - Partial Xor Enumeration

[問題ページ](https://atcoder.jp/contests/abc283/tasks/abc283_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：作れる数を2進法のように並べる**

## 問題の要約

数列 A のいくつかを選んで XOR した値の種類を、小さい順に s_1, s_2, … とします。s_L〜s_R を答えてください。

- N ≤ 2×10^5、A_i < 2^60、R − L ≤ 2×10^5

## 考え方

### 基底を作る

XOR で作れる数は、少ない個数の「**基底**」だけで全部表せます。掃き出し法で、多くても60個の基底にします。

さらに、「基底のそれぞれの一番上のビットは、ほかの基底では 0」になるように整えます。

### 小さい順に並べる

整えた基底を小さい順に `b_0, b_1, b_2, …` とすると、作れる数の大小は「どの基底を使ったか」の、**大きい基底から見た順番**と同じになります。これは2進法の数え方と同じです。

だから、x 番目（0 から数える）の数は、x を2進法で表して、1 になっている桁の基底を全部 XOR したものです。

```
x = 0 → 0、x = 1 → b_0、x = 2 → b_1、x = 3 → b_0 ^ b_1、…
```

これを L − 1 から R − 1 まで、numpy でまとめて計算します。

## 小さい例で確認

入力
```text
3 2 4
3 5 6
```

出力
```text
3 5 6
```

作れるのは 0, 3, 5, 6 の4つです。

## コード

```python
import numpy as np


def main():
    N, L, R = map(int, input().split())
    basis = []
    for a in map(int, input().split()):
        for b in basis:
            if a ^ b < a:  # b の一番上のビットを消せる
                a ^= b
        if a:
            basis.append(a)
    # 一番上のビットが、ほかの基底では 0 になるように整える
    basis.sort()
    for i in range(len(basis)):
        top = 1 << (basis[i].bit_length() - 1)
        for j in range(len(basis)):
            if j != i and basis[j] & top:
                basis[j] ^= basis[i]
    x = np.arange(L - 1, R, dtype=np.int64)
    ans = np.zeros(len(x), dtype=np.int64)
    for i, b in enumerate(basis):
        ans ^= np.where((x >> i) & 1 == 1, b, 0)
    print(*ans.tolist())


main()
```

計算量：O(N log(最大値) + (R − L) log(最大値))

## 間違えやすいところ

- 何も選ばないときの 0 も、必ず入ります。

## 覚えておきたいこと

XOR で作れる数は、**整えた基底を2進法の桁**と見れば、小さい順に並べられる。
