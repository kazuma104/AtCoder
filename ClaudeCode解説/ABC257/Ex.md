# ABC257 Ex - Dice Sum 2

[問題ページ](https://atcoder.jp/contests/abc257/tasks/abc257_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2次式を直線の最大値にする**

## 問題の要約

N 個のサイコロ（目 A_ij、価格 C_i）から K 個買います。「出た目の合計の2乗 − 価格の合計」の期待値の最大値を求めてください（mod 998244353）。

- N ≤ 1000

## 考え方

### 期待値の式

サイコロ i の目の合計を x_i とします。合計の2乗の期待値は `(平均の合計)² + (分散の合計)` なので、全体を36倍すると、

```
X² + Y     X = Σ x_i、Y = Σ (6 × (目の2乗の合計) − x_i² − 36 × C_i)
```

となります。K 個選んで X² + Y を最大にすればよいです。

### 2乗を1次式に

どんな λ でも `X² ≥ λX − λ²/4` で、λ = 2X のとき等しくなります。だから、

```
X² + Y の最大 = λ を動かしたときの、(λX + Y の最大) − λ²/4 の最大
```

λ を決めれば、`λX + Y` を最大にするのは簡単で、`λ x_i + y_i` の**大きい順に K 個**選ぶだけです。λ は整数（2X）だけを考えれば十分です。

### λ の範囲を分けて調べる

λ を増やすと、選ぶ組が少しずつ変わります。両端 lo と hi での一番良い組が分かっているとき、2つの直線が交わる λ を調べます。そこでもっと良い組があれば、範囲を2つに分けて続けます。もう良い組がなければ、その範囲は終わりです。出てきた全部の組で X² + Y を計算し、最大をとります。

## 小さい例で確認

入力
```text
2 1
1 1
1 1 1 1 1 1
2 2 2 2 2 2
```

出力
```text
3
```

2つ目を買うと 4 − 1 = 3 です。

## コード

```python
import sys
import numpy as np


def main():
    data = np.array(sys.stdin.read().split(), dtype=np.int64)
    N, K = int(data[0]), int(data[1])
    C = data[2:2 + N]
    A = data[2 + N:].reshape(N, 6)
    x = A.sum(axis=1)
    y = 6 * (A * A).sum(axis=1) - x * x - 36 * C

    best = -10**30

    def choose(t):  # t * X + Y を最大にする K 個
        nonlocal best
        chosen = np.argpartition(-(t * x + y), K - 1)[:K]
        X, Y = int(x[chosen].sum()), int(y[chosen].sum())
        best = max(best, X * X + Y)
        return X, Y

    lo, hi = 0, 2 * int(x.max()) * K
    stack = [(lo, choose(lo), hi, choose(hi))]
    while stack:
        lo, (X1, Y1), hi, (X2, Y2) = stack.pop()
        if hi - lo <= 1 or X1 >= X2:
            continue
        m = (Y1 - Y2) // (X2 - X1)  # 2 つの直線が交わる所
        m = min(max(m, lo), hi - 1)
        # m と m+1 で、今の 2 つより良い組があるか
        left = choose(m)
        if m * left[0] + left[1] > max(m * X1 + Y1, m * X2 + Y2):
            stack.append((lo, (X1, Y1), m, left))
        right = choose(m + 1)
        if (m + 1) * right[0] + right[1] > max((m + 1) * X1 + Y1, (m + 1) * X2 + Y2):
            stack.append((m + 1, right, hi, (X2, Y2)))
    MOD = 998244353
    print(best % MOD * pow(36, MOD - 2, MOD) % MOD)


main()
```

計算量：O((組の変わる回数) × N)

## 間違えやすいところ

- 余りをとる前の、本当の大きさで最大をくらべなければなりません。

## 覚えておきたいこと

2乗の最大化は、**λX − λ²/4 の最大**と見て、「λ を決めて大きい順に選ぶ」問題に変える。
