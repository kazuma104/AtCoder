# ABC332 F - Random Update Query

[問題ページ](https://atcoder.jp/contests/abc332/tasks/abc332_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：「掛けて足す」を区間に行う**

## 問題の要約

数列 A に対して、M 回、「L_i〜R_i からランダムに場所 p を1つ選び、A_p を X_i に変える」を行います。最後のそれぞれの A_i の期待値を求めてください（mod 998244353）。

- N, M ≤ 2×10^5

## 考え方

区間の長さを `len = R − L + 1` とします。区間の中の場所の期待値 E は、1回の操作で、

```
E → E × (1 − 1/len) + X × (1/len)
```

に変わります（確率 1/len で X になり、それ以外はそのまま）。区間の全部の場所に、同じ「**a を掛けて b を足す**」計算をすればよいです。

これは、**遅延セグメント木**でできます。それぞれの区間に、「後で行う (a, b)」を持たせます。

- (a, b) の後に (c, d) を行うと、`(a c, b c + d)`
- 下に進む前に、上に残っている計算を子に渡す（順番を守るため）

最後に、全部を下まで渡して、それぞれの場所の値を求めます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5 2
3 1 4 1 5
1 2 2
2 4 0
```

出力
```text
499122179 1 665496238 665496236 5
```

1番目は (3 + 2) ÷ 2 = 5/2 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    MOD = 998244353
    inv = [0, 1] + [0] * N
    for i in range(2, N + 1):
        inv[i] = MOD - MOD // i * inv[MOD % i] % MOD
    size, log = 1, 0
    while size < N:
        size *= 2
        log += 1
    mul = [1] * (2 * size)
    add = [0] * (2 * size)

    def push(v):
        a, b = mul[v], add[v]
        if a != 1 or b != 0:
            for u in (2 * v, 2 * v + 1):
                mul[u] = mul[u] * a % MOD
                add[u] = (add[u] * a + b) % MOD
            mul[v], add[v] = 1, 0

    for q in range(2 + N, 2 + N + 3 * M, 3):
        l, r, x = data[q:q + 3]
        p = inv[r - l + 1]
        a = (1 - p) % MOD
        b = x * p % MOD
        l += size - 1
        r += size
        for i in range(log, 0, -1):
            push(l >> i)
            if l >> i != r - 1 >> i:
                push(r - 1 >> i)
        while l < r:
            if l & 1:
                mul[l] = mul[l] * a % MOD
                add[l] = (add[l] * a + b) % MOD
                l += 1
            if r & 1:
                r -= 1
                mul[r] = mul[r] * a % MOD
                add[r] = (add[r] * a + b) % MOD
            l >>= 1
            r >>= 1
    for v in range(1, size):
        push(v)
    print(*[(data[2 + i] * mul[size + i] + add[size + i]) % MOD for i in range(N)])


main()
```

計算量：O(N + M log N)

## 間違えやすいところ

- 「掛けて足す」計算は、順番を入れかえると結果が変わります。

## 覚えておきたいこと

期待値の区間更新は、**「掛けて足す」の遅延セグメント木**。
