# ABC389 G - Odd Even Graph

[問題ページ](https://atcoder.jp/contests/abc389/tasks/abc389_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：距離ごとの層を重ねる。多項式は、点での値で計算**

## 問題の要約

N 頂点（偶数）、M 辺のつながった単純なグラフ（頂点に番号付き）のうち、頂点 1 からの距離が偶数の頂点と、奇数の頂点の個数が等しいものを数えます。`M = N−1, …, N(N−1)/2` の全部について、素数 P で割った余りを答えてください。

- N ≤ 30

## 考え方

### 距離の層

頂点を、1 からの距離で層に分けます。辺は、同じ層の中か、隣の層の間にしかありません。前の層が a 個、次の層が b 個のとき、辺の本数を z の指数で表すと、

- 次の層のそれぞれの頂点は、前の層と1本以上つながる：`((1 + z)^a − 1)^b`
- 次の層の中の辺は自由：`(1 + z)^{b(b−1)/2}`

どの頂点を層に入れるかは、層の大きさ b ごとに `1/b!` を掛け、最後に `(N − 1)!` を掛けます。

### DP

`dp[偶数の層の合計][奇数の層の合計][最後の層の大きさ]`（最後の層の偶奇も）を、z の多項式として持ちます。

### 多項式を点で持つ

多項式の掛け算は重いです。そこで、z に `0, 1, 2, …, D`（D = N(N−1)/2 ≤ 435）を入れたときの**値**だけを持ちます。掛け算は、点ごとの掛け算になります（numpy で 436 個まとめて）。

最後に、値から係数にもどします（**ラグランジュ補間**）。D が 435 と小さいので、O(D²) で十分です。

## 小さい例で確認

入力
```text
4 998244353
```

出力
```text
12 9 3 0
```

公式の例と同じです。

## コード

```python
import numpy as np


def main():
    N, P = map(int, input().split())
    half = N // 2
    D = N * (N - 1) // 2
    z = np.arange(D + 1, dtype=np.int64)
    # power[a] = (1 + z)^a
    power = [np.ones(D + 1, dtype=np.int64)]
    for _ in range(D):
        power.append(power[-1] * (z + 1) % P)
    inv_fact = [1] * (N + 1)
    for i in range(1, N + 1):
        inv_fact[i] = inv_fact[i - 1] * pow(i, -1, P) % P
    # layer[a][b]：前の層が a 個、次の層が b 個
    layer = [[None] * (half + 1) for _ in range(half + 1)]
    for a in range(1, half + 1):
        one = np.ones(D + 1, dtype=np.int64)
        for b in range(1, half + 1):
            one = one * (power[a] - 1) % P
            layer[a][b] = one * power[b * (b - 1) // 2] % P * inv_fact[b] % P
    # dp[(最後の層と同じ偶奇の合計, 違う偶奇の合計)][最後の層の大きさ]、偶奇ごとに分ける
    dp = {(0, 1, 0, 1): np.ones(D + 1, dtype=np.int64)}
    result = np.zeros(D + 1, dtype=np.int64)
    # 頂点の合計が小さい順に処理する
    by_total = [[] for _ in range(N + 1)]
    by_total[1].append((0, 1, 0, 1))
    for total in range(1, N):
        for key in by_total[total]:
            parity, same, other, a = key  # 最後の層の偶奇、同じ偶奇の合計、違う偶奇の合計
            value = dp.pop(key) % P
            for b in range(1, half - other + 1):
                new = (1 - parity, other + b, same, b)
                add = value * layer[a][b] % P
                if new in dp:
                    dp[new] += add
                else:
                    dp[new] = add
                    by_total[total + b].append(new)
    for value in dp.values():  # 残りは、合計が N で、偶数と奇数が半分ずつ
        result = (result + value) % P
    for i in range(1, N):
        result = result * i % P
    # ラグランジュ補間：Σ y_i Π_{j≠i} (z - j) / (i - j)
    whole = [1]  # Π (z - j)
    for j in range(D + 1):
        new = [0] * (len(whole) + 1)
        for k, c in enumerate(whole):
            new[k + 1] = (new[k + 1] + c) % P
            new[k] = (new[k] - j * c) % P
        whole = new
    fact = [1] * (D + 1)
    for i in range(1, D + 1):
        fact[i] = fact[i - 1] * i % P
    weight = []
    for i in range(D + 1):
        d = fact[i] * fact[D - i] % P * (-1) ** (D - i)
        weight.append(int(result[i]) * pow(d, -1, P) % P)
    weight = np.array(weight, dtype=np.int64)
    points = np.arange(D + 1, dtype=np.int64)
    answer = [0] * (D + 1)
    quotient = np.zeros(D + 1, dtype=np.int64)  # whole を (z - i) で割った商の係数
    for k in range(D, -1, -1):
        quotient = (whole[k + 1] + points * quotient) % P
        answer[k] = int((quotient * weight % P).sum()) % P
    print(*answer[N - 1:])


main()
```

計算量：O(N⁵ × 小さい定数 + D²)（1回の計算は 436 個まとめて）

## 間違えやすいところ

- 頂点 1 の距離は 0 なので、偶数の側に入ります。

## 覚えておきたいこと

最短距離の条件があるグラフの数え上げは、**層を1つずつ加える**。重い多項式は、値で持って最後に補間する。
