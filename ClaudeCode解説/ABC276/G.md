# ABC276 G - Count Sequences

[問題ページ](https://atcoder.jp/contests/abc276/tasks/abc276_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3で割った余りの変化を、差に直す**

## 問題の要約

0〜M の整数からなる長さ N の数列で、小さい順（同じでもよい）に並び、隣同士を3で割った余りが違うものは何通りですか（998244353 で割った余り）。

- N, M ≤ 10^7

## 考え方

隣同士の差 d_i は、3で割った余りが 0 ではないので、`3 × q + 1` か `3 × q + 2` です。最初の数も `3 × q + r`（r = 0, 1, 2）と書きます。

`+2` の差が t 個あるとすると、最後の数は、

```
3 × (q の合計) + r + (N − 1) + t
```

で、これが M 以下でなければなりません。q の合計が `K = (M − (N−1) − r − t) ÷ 3`（切り捨て）以下になるように、N 個の 0 以上の整数 q を決める方法は、`C(K + N, N)` 通りです。

だから、答えは、

```
Σ_{r = 0, 1, 2} Σ_t C(N−1, t) × C(K + N, N)
```

です。

### 階乗を速く計算する

10^7 までの階乗を Python のループで作ると遅いです。numpy で、数を**正方形の表**に並べ、「横に順に掛ける」「各行の最後の積を次の行に掛ける」とすれば、約6000回のまとめた計算で済みます。

## 小さい例で確認

入力
```text
2 3
```

出力
```text
5
```

(0,1), (0,2), (1,2), (1,3), (2,3) です。

## コード

```python
import numpy as np

MOD = 998244353


def running_product(x):  # 長さ s*s の配列の、先頭からの積（mod）
    s = int(len(x) ** 0.5)
    x = x.reshape(s, s)
    for j in range(1, s):  # 行の中で
        x[:, j] = x[:, j] * x[:, j - 1] % MOD
    for i in range(1, s):  # 前の行までの積を掛ける
        x[i] = x[i] * x[i - 1, -1] % MOD
    return x.ravel()


N, M = map(int, input().split())
rest = M - (N - 1)
if rest < 0:
    print(0)
else:
    top = max(N, rest // 3 + N) + 1
    s = int(top**0.5) + 2
    x = np.arange(s * s, dtype=np.int64)
    x[0] = 1
    fact = running_product(x)
    # 1 ÷ 階乗：一番上の逆元に、大きい数から順に掛けていく
    x = np.arange(s * s, 0, -1, dtype=np.int64)
    x[0] = pow(int(fact[-1]), MOD - 2, MOD)
    inv = running_product(x)[::-1]

    ans = 0
    for r in range(3):
        t = np.arange(min(N - 1, rest - r) + 1)
        if len(t) == 0:
            continue
        K = (rest - r - t) // 3
        ways = inv[t] * inv[N - 1 - t] % MOD
        ways = ways * (fact[K + N] * inv[K] % MOD) % MOD
        ans += int(ways.sum() % MOD)
    # t や K によらない部分は最後に掛ける
    print(ans * int(fact[N - 1]) % MOD * int(inv[N]) % MOD)
```

計算量：O(N + M)

## 間違えやすいところ

- 最初の数だけは、3で割った余りが 0 でもよいです。

## 覚えておきたいこと

小さい順の数列は、**隣同士の差**に直す。「合計が K 以下」は、余りの1つを足して組み合わせで数える。
