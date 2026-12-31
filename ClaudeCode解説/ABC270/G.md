# ABC270 G - Sequence in mod P

[問題ページ](https://atcoder.jp/contests/abc270/tasks/abc270_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：動かない点をもとにして、累乗の問題にする**

## 問題の要約

`X_0 = S`、`X_i = (A × X_{i−1} + B) を P で割った余り`（P は素数）とします。`X_i = G` となる最小の i を求めてください（なければ −1）。

- P ≤ 10^9、T ≤ 100

## 考え方

### 特別な場合

- S = G → 0
- A = 0 → X_1 以降は全部 B。G = B なら 1、そうでなければ −1
- A = 1 → B ずつ増える。B = 0 なら −1、そうでなければ `(G − S) ÷ B`（mod の割り算）

### それ以外

`c = A c + B` となる**動かない点** c = B ÷ (1 − A) を使うと、

```
X_i − c = A^i × (S − c)
```

と、掛け算だけの式になります。S = c なら、ずっと c のままなので −1 です。そうでなければ、`A^i = (G − c) ÷ (S − c)` となる最小の i を求めればよいです。右辺が 0 なら −1 です。

### 累乗の指数を求める（離散対数）

**ベビーステップ・ジャイアントステップ法**を使います。`m ≒ √P` として、`i = m k − j`（0 ≤ j < m）と表すと、

```
A^(m k) = t × A^j
```

右辺を j = 0〜m−1 の全部について辞書に入れ（同じ値なら大きい j を残す）、左辺を k = 1, 2, … と調べます。どちらも約3万回です。

## 小さい例で確認

入力
```text
2
7 2 1 1 0
5 1 0 2 3
```

出力
```text
2
-1
```

1 → 3 → 0 です。

## コード

```python
from math import isqrt


def solve(P, A, B, S, G):
    if S == G:
        return 0
    if A == 0:
        return 1 if G == B else -1
    if A == 1:
        return (G - S) * pow(B, P - 2, P) % P if B else -1
    c = B * pow(1 - A, P - 2, P) % P  # 動かない点
    if S == c or G == c:
        return -1
    t = (G - c) * pow(S - c, P - 2, P) % P
    # A^i = t となる最小の i
    m = isqrt(P) + 1
    table = {}
    x = t
    for j in range(m):
        table[x] = j  # 同じ値なら、大きい j で上書き
        x = x * A % P
    big = pow(A, m, P)
    x = 1
    for k in range(1, m + 1):
        x = x * big % P
        if x in table:
            return m * k - table[x]
    return -1


for _ in range(int(input())):
    print(solve(*map(int, input().split())))
```

計算量：O(T√P)

## 間違えやすいところ

- P = 2 のときも、A は 0 か 1 なので、特別な場合だけで済みます。

## 覚えておきたいこと

`x → Ax + B` の繰り返しは、**動かない点を引く**と、ただの累乗になる。指数は √ で分けて探す。
