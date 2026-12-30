# ABC303 Ex - Constrained Tree Degree

[問題ページ](https://atcoder.jp/contests/abc303/tasks/abc303_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：次数の列から、木の個数が分かる**

## 問題の要約

N 頂点の木（頂点に番号付き）のうち、どの頂点の次数も集合 S に入っているものは何通りですか（998244353 で割った余り）。

- N ≤ 2×10^5

## 考え方

### 次数を決めたときの個数

頂点の次数が `d_1, …, d_N` である木の個数は、

```
(N − 2)! ÷ ( (d_1 − 1)! (d_2 − 1)! … (d_N − 1)! )
```

と知られています（**プリューファー列**：木は、長さ N − 2 の頂点の列と1対1に対応し、頂点 i は `d_i − 1` 回出てくる）。

### 多項式で足し合わせる

次数の選び方の全部について足すには、

```
f(x) = Σ_{s ∈ S} x^(s−1) ÷ (s−1)!
```

を N 乗して、`x^(N−2)` の係数を見ればよいです。それに `(N − 2)!` を掛けたものが答えです。

### N 乗を求める

「2乗する」「f を掛ける」を、N の2進数の上の桁から順に行います（**繰り返し2乗法**）。掛け算は FFT で行い、x^(N−2) より大きい次数は捨てます。

木には必ず葉があるので、1 が S になければ、答えは自然に 0 になります。

## 小さい例で確認

入力
```text
4 2
1 3
```

出力
```text
4
```

1つの頂点に、ほかの3つがつながる形だけで、中心の選び方が4通りです。

## コード

```python
import numpy as np

MOD = 998244353


def main():
    N, K = map(int, input().split())
    S = list(map(int, input().split()))
    n = N - 1  # 0 〜 N-2 次まで
    fact = [1] * N
    for i in range(1, N):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * N
    inv[-1] = pow(fact[-1], MOD - 2, MOD)
    for i in range(N - 1, 0, -1):
        inv[i - 1] = inv[i] * i % MOD
    f = np.zeros(n, dtype=np.int64)
    for s in S:
        f[s - 1] = inv[s - 1]
    size = 2 * n
    while size % 8:
        size += 1

    def transform(a):  # 15 ビットずつに分けて FFT
        return np.fft.rfft(a >> 15, size), np.fft.rfft(a & 32767, size)

    def multiply(p, q):
        a = np.rint(np.fft.irfft(p[0] * q[0], size)[:n]).astype(np.int64) % MOD
        b = np.rint(np.fft.irfft(p[0] * q[1] + p[1] * q[0], size)[:n]).astype(np.int64) % MOD
        c = np.rint(np.fft.irfft(p[1] * q[1], size)[:n]).astype(np.int64) % MOD
        return (((a << 15) + b) % MOD * 32768 + c) % MOD

    F = transform(f)
    result = f
    for bit in bin(N)[3:]:
        T = transform(result)
        result = multiply(T, T)
        if bit == "1":
            result = multiply(transform(result), F)
    print(int(result[N - 2]) * fact[N - 2] % MOD)


main()
```

計算量：O(N log² N)

## 間違えやすいところ

- 頂点には番号が付いているので、同じ形でも、番号が違えば別の木です。

## 覚えておきたいこと

次数で決まる木の個数は、**(N−2)! ÷ Π (d_i − 1)!**。多項式の N 乗で足し合わせる。
