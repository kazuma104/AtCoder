# ABC357 F - Two Sequence Queries

[問題ページ](https://atcoder.jp/contests/abc357/tasks/abc357_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3つの合計を持つ遅延セグメント木**

## 問題の要約

数列 A, B に対して、「A の l〜r に x を足す」「B の l〜r に x を足す」「l〜r の `A_i × B_i` の合計を答える」を Q 回行ってください（mod 998244353）。

- N, Q ≤ 2×10^5

## 考え方

A の範囲に x を足すと、`Σ (A_i + x) B_i = Σ A_i B_i + x Σ B_i` となります。だから、**B の合計**があれば、積の合計の変化が計算できます。B に足すときも同じで、A の合計が必要です。

そこで、**遅延セグメント木**のそれぞれの区間に、

- A の合計、B の合計、`A × B` の合計
- まだ子に伝えていない「A に足す数 x」「B に足す数 y」

を持たせます。区間（長さ len）に (x, y) を足すときは、

```
AB += x × B + y × A + x × y × len
A += x × len
B += y × len
```

です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5 6
1 3 5 6 8
3 1 2 1 2
3 1 3
1 2 5 3
3 1 3
1 1 3 1
2 5 5 2
3 1 5
```

出力
```text
16
25
84
```

最初は 3 + 3 + 10 = 16 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    MOD = 998244353
    size, LOG = 1, 0
    while size < N:
        size *= 2
        LOG += 1
    A = [0] * (2 * size)
    B = [0] * (2 * size)
    AB = [0] * (2 * size)
    X = [0] * (2 * size)
    Y = [0] * (2 * size)
    length = [1] * (2 * size)
    for i in range(N):
        a, b = data[2 + i], data[2 + N + i]
        A[size + i] = a
        B[size + i] = b
        AB[size + i] = a * b % MOD
    for v in range(size - 1, 0, -1):
        length[v] = 2 * length[2 * v]
        A[v] = A[2 * v] + A[2 * v + 1]
        B[v] = B[2 * v] + B[2 * v + 1]
        AB[v] = (AB[2 * v] + AB[2 * v + 1]) % MOD

    def apply(v, x, y):
        n = length[v]
        AB[v] = (AB[v] + x * (B[v] % MOD) + y * ((A[v] + x * n) % MOD)) % MOD
        A[v] = (A[v] + x * n) % MOD
        B[v] = (B[v] + y * n) % MOD
        X[v] = (X[v] + x) % MOD
        Y[v] = (Y[v] + y) % MOD

    def push(v):
        if X[v] or Y[v]:
            apply(2 * v, X[v], Y[v])
            apply(2 * v + 1, X[v], Y[v])
            X[v] = Y[v] = 0

    out = []
    p = 2 + 2 * N
    for _ in range(Q):
        t = data[p]
        l = data[p + 1] - 1 + size
        r = data[p + 2] + size
        for i in range(LOG, 0, -1):
            if l >> i << i != l:
                push(l >> i)
            if r >> i << i != r:
                push(r - 1 >> i)
        a, b = l, r
        if t == 3:
            s = 0
            while l < r:
                if l & 1:
                    s += AB[l]
                    l += 1
                if r & 1:
                    r -= 1
                    s += AB[r]
                l >>= 1
                r >>= 1
            out.append(s % MOD)
            p += 3
        else:
            x = data[p + 3]
            x, y = (x, 0) if t == 1 else (0, x)
            while l < r:
                if l & 1:
                    apply(l, x, y)
                    l += 1
                if r & 1:
                    r -= 1
                    apply(r, x, y)
                l >>= 1
                r >>= 1
            for i in range(1, LOG + 1):
                for v in {a >> i if a >> i << i != a else 0, b - 1 >> i if b >> i << i != b else 0}:
                    if v:
                        A[v] = (A[2 * v] + A[2 * v + 1]) % MOD
                        B[v] = (B[2 * v] + B[2 * v + 1]) % MOD
                        AB[v] = (AB[2 * v] + AB[2 * v + 1]) % MOD
            p += 4
    print("\n".join(map(str, out)))


main()
```

計算量：O(N + Q log N)

## 間違えやすいところ

- x と y を同時に足すときは、`x × y × len` の分も忘れないようにします。

## 覚えておきたいこと

積の合計は、**それぞれの合計もいっしょに持てば**、区間に足す操作ができる。
