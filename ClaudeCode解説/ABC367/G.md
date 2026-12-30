# ABC367 G - Sum of (XOR^K or 0)

[問題ページ](https://atcoder.jp/contests/abc367/tasks/abc367_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：個数の余りも、アダマール変換の中で計算する**

## 問題の要約

数列 A の空でない部分列のうち、長さが M の倍数のものについて、`（XOR）^K` を合計してください（998244353 で割った余り）。

- N, K ≤ 2×10^5、M ≤ 100、A_i < 2^20

## 考え方

### 式にする

XOR が x で、長さが M の倍数の部分列の個数 `g(x)` が分かれば、答えは `Σ g(x) × x^K` です。

長さを数えるために文字 y を使うと、g は「`(1 + y × [A_i])` を全部掛けたもの」です（[ ] は XOR の掛け算、y は `y^M = 1` として扱う）。

### アダマール変換

XOR の掛け算は、**アダマール変換**すると、普通の掛け算になります。w 番目では、それぞれの因子は `1 + y` か `1 − y` のどちらかになります。

`1 + y` になる個数を p とすると、w 番目の値は `(1 + y)^p (1 − y)^{N−p}` で、ほしいのは、y の指数が M の倍数の項の合計 `f(p)` です。p は、A の個数の表を変換すれば分かります（`p = (N + 変換した値) ÷ 2`）。

### f(p) を p = 0〜N で求める

p を長さ L = 500 くらいの区間に分けます。`p = s + i`（0 ≤ i ≤ L）なら、

```
(1+y)^p (1−y)^{N−p} = 【(1+y)^s (1−y)^{N−s−L}】 × 【(1+y)^i (1−y)^{L−i}】
```

右の【 】は区間によらないので、i ごとの表を1回作るだけです。左の【 】は、区間ごとに1つの、長さ M の列です。だから、f は「表 × 列」という行列の掛け算でまとめて計算できます。

最後に、f を並べてアダマール変換でもどせば（2^20 で割る）、g が分かります。空の部分列は、XOR が 0 なので、`0^K = 0` となって影響しません。

## 小さい例で確認

入力
```text
3 2 2
1 2 3
```

出力
```text
14
```

長さ2の XOR は 3, 2, 1 で、9 + 4 + 1 = 14 です。

## コード

```python
import numpy as np

MOD = 998244353


def matmul(A, B):  # 行列の掛け算（15 ビットずつに分ける）
    high = (A >> 15) @ B % MOD
    low = (A & 32767) @ B % MOD
    return ((high << 15) + low) % MOD


def circulant(a):  # y^M = 1 での「a を掛ける」を行列にする
    M = len(a)
    i = np.arange(M)
    return a[(i[:, None] - i[None, :]) % M]


def hadamard(a):
    n = len(a)
    k = 1
    while k < n:
        b = a.reshape(-1, 2, k)
        x = b[:, 0] + b[:, 1]
        y = b[:, 0] - b[:, 1]
        b[:, 0] = x % MOD
        b[:, 1] = y % MOD
        k *= 2
    return a


def power(a, n):  # y^M = 1 での n 乗
    M = len(a)
    result = np.zeros(M, dtype=np.int64)
    result[0] = 1
    while n:
        if n & 1:
            result = matmul(circulant(a), result)
        a = matmul(circulant(a), a)
        n >>= 1
    return result


def main():
    N, M, K = map(int, input().split())
    A = np.array(input().split(), dtype=np.int64)
    size = 1 << 20
    one = np.zeros(M, dtype=np.int64)
    one[0] = 1
    plus, minus = one.copy(), one.copy()
    plus[1 % M] += 1
    minus[1 % M] -= 1
    minus %= MOD
    # table[i] = (1+y)^i (1-y)^(L-i)
    L = min(N, 500)
    table = one[None, :]
    for _ in range(L):
        shifted = np.roll(table, 1, axis=1)
        last = table[-1:] + shifted[-1:]
        table = np.concatenate([(table - shifted) % MOD, last % MOD])
    f = np.zeros(N + 1, dtype=np.int64)
    # 区間の始まり s = 0, L, 2L, … と、最後に N - L
    starts = list(range(0, N - L + 1, L))
    count = len(starts)
    step_plus, step_minus = circulant(power(plus, L)), circulant(power(minus, L))
    P = [one]
    for _ in range(count - 1):
        P.append(matmul(step_plus, P[-1]))
    R = [power(minus, N - L - starts[-1])]
    for _ in range(count - 1):
        R.append(matmul(step_minus, R[-1]))
    R.reverse()
    if starts[-1] != N - L:
        starts.append(N - L)
        P.append(power(plus, N - L))
        R.append(one)
    left = np.array([matmul(circulant(p), r) for p, r in zip(P, R)])
    back = left[:, -np.arange(M) % M]  # 掛けて y^0 になる相手
    values = matmul(table, back.T)
    for j, s in enumerate(starts):
        f[s:s + L + 1] = values[:, j]
    # アダマール変換
    count = np.bincount(A, minlength=size).astype(np.int64)
    k = 1
    while k < size:
        b = count.reshape(-1, 2, k)
        x = b[:, 0] + b[:, 1]
        b[:, 1] = b[:, 0] - b[:, 1]
        b[:, 0] = x
        k *= 2
    g = hadamard(f[(N + count) // 2])
    x = np.arange(size, dtype=np.int64)
    score = np.ones(size, dtype=np.int64)
    while K:
        if K & 1:
            score = score * x % MOD
        x = x * x % MOD
        K >>= 1
    total = int((g * score % MOD).sum()) % MOD
    print(total * pow(size, -1, MOD) % MOD)


main()
```

計算量：O(N M + 2^20 × 20)

## 間違えやすいところ

- 部分列の個数は、値が同じでも、場所が違えば別のものとして数えます。

## 覚えておきたいこと

XOR の数え上げは**アダマール変換**。変換した後の値が「2種類の因子の個数」だけで決まるなら、その個数ごとに計算する。
