# ABC290 F - Maximum Diameter

[問題ページ](https://atcoder.jp/contests/abc290/tasks/abc290_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：長くしたい木は、一本道に葉を付ける**

## 問題の要約

長さ N の正の整数の列 X について、「i 番目の頂点の次数（辺の数）が X_i である木」の直径の最大値を f(X) とします（木がなければ 0）。全部の X についての f の合計を求めてください（T 個の N に答える。998244353 で割った余り）。

- T ≤ 2×10^5、N ≤ 10^6

## 考え方

### 木があるとき

次数の合計が `2(N − 1)` で、どれも1以上なら、木を作れます。

### 直径の最大

次数が2以上の頂点（葉でない頂点）を k 個とすると、それを一本道に並べ、両端に葉を付ければ、直径は `k + 1` です。これが最大です。

### 数える

`Y_i = X_i − 1` とすると、Y の合計は `N − 2` です。0 でない Y が k 個のものは、

- 場所の選び方：`C(N, k)`
- N − 2 を k 個の正の数に分ける方法：`C(N − 3, k − 1)`

だから、答えは `Σ_k (k + 1) × C(N, k) × C(N − 3, k − 1)` です。

### 式をまとめる

**ヴァンデルモンドの公式**（`Σ C(a, i) C(b, c − i) = C(a + b, c)`）と、`k C(N, k) = N C(N − 1, k − 1)` を使うと、

```
答え = C(2N − 3, N − 2) + N × C(2N − 4, N − 3)
```

となり、階乗を用意しておけば、1つの N につき O(1) で計算できます。

## 小さい例で確認

入力
```text
2
2
3
```

出力
```text
1
6
```

N = 3 は (1,1,2) の並べ方が3通りで、どれも直径2です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    MOD = 998244353
    size = 2 * max(data[1:]) + 1
    fact = [1] * size
    for i in range(1, size):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * size
    inv[-1] = pow(fact[-1], MOD - 2, MOD)
    for i in range(size - 1, 0, -1):
        inv[i - 1] = inv[i] * i % MOD

    def comb(n, r):
        if r < 0 or r > n:
            return 0
        return fact[n] * inv[r] % MOD * inv[n - r] % MOD

    out = [(comb(2 * n - 3, n - 2) + n * comb(2 * n - 4, n - 3)) % MOD for n in data[1:]]
    print("\n".join(map(str, out)))


main()
```

計算量：O(max N + T)

## 間違えやすいところ

- N = 2 のときは、2つの頂点をつなぐだけなので 1 です。上の式でも正しく 1 になります。

## 覚えておきたいこと

`Σ C(a, i) C(b, c − i)` の形が出たら、**ヴァンデルモンドの公式**で1つにまとまる。
