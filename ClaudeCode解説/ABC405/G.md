# ABC405 G - Range Shuffle Query

[問題ページ](https://atcoder.jp/contests/abc405/tasks/abc405_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：Mo の方法と、値の平方分割**

## 問題の要約

数列 A と質問 (L, R, X) があります。A の L 番目から R 番目のうち、X 未満のものだけを取り出して自由に並べ替えるとき、できる列は何通りですか（998244353 で割った余り）。

- N, Q ≤ 2.5×10^5

## 考え方

X 未満のものが全部で n 個、値 v が c_v 個あるとすると、答えは

```
n! ÷ Π_{v < X} (c_v)!
```

です。

### Mo の方法

質問を先に全部読み、L を決まった大きさのかたまりに分けて、「かたまりの順、その中では R の順」に並べます。区間のはしを1つずつ動かしながら、全部の質問を回ると、動かす回数は約 `N √Q` 回になります。

1つ加わって c_v が c になるときは、積に `1/c` を掛け、1つ減って c_v が c から c − 1 になるときは、c を掛けます。

### X 未満だけを取り出す

動かす回数がとても多いので、1回は O(1) でなければなりません。そこで、値を大きさ 512 のかたまりに分け（**平方分割**）、かたまりごとの「積」だけを直します。個数 n は、別に **BIT** で先に求めておきます。

質問のときは、X より小さいかたまり（500 個以下）の積を全部掛け、はしのかたまりは、値を1つずつ見ます。質問は `Q × 1000` 回で済みます。

とても計算が多い問題です。**PyPy** で提出してください（それでも、制限時間に近くなります）。

## 小さい例で確認

入力
```text
4 2
1 2 1 3
1 4 3
2 4 4
```

出力
```text
3
6
```

1つ目は {1, 2, 1} の並べ方で 3 通りです。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    MOD = 998244353
    N, Q = data[0], data[1]
    A = data[2:2 + N]
    p = 2 + N
    S = max(1, int(1.7 * N / Q**0.5))
    keys = []
    for q in range(Q):
        l, r = data[p + 3 * q] - 1, data[p + 3 * q + 1]
        b = l // S
        # かたまりごとに、R の向きを交互に変える
        keys.append((b << 38) | ((N - r if b & 1 else r) << 19) | q)
    keys.sort()
    n = N + 2
    fact = [1] * n
    for i in range(1, n):
        fact[i] = fact[i - 1] * i % 998244353
    inv = [1] * n  # inv[i] = 1 / i
    for i in range(2, n):
        inv[i] = (MOD - MOD // i) * inv[MOD % i] % 998244353
    inv_fact = [1] * n
    for i in range(1, n):
        inv_fact[i] = inv_fact[i - 1] * inv[i] % 998244353
    count = [0] * n
    blocks = (n >> 9) + 1
    product = [1] * blocks
    ans = [0] * Q
    # below[q] = 区間の中の、X 未満のものの個数を BIT で先に求める
    order = [[] for _ in range(N + 1)]
    for q in range(Q):
        order[data[p + 3 * q] - 1].append(~q)
        order[data[p + 3 * q + 1]].append(q)
    below = [0] * Q
    bit = [0] * n
    for i in range(N + 1):
        for q in order[i]:
            j = data[p + 3 * (q if q >= 0 else ~q) + 2] - 1
            m = 0
            while j:
                m += bit[j]
                j &= j - 1
            if q >= 0:
                below[q] += m
            else:
                below[~q] -= m
        if i < N:
            j = A[i]
            while j < n:
                bit[j] += 1
                j += j & -j
    left = right = 0  # 今の区間は [left, right)
    for key in keys:
        q = key & (1 << 19) - 1
        l, r, x = data[p + 3 * q] - 1, data[p + 3 * q + 1], data[p + 3 * q + 2]
        for i in range(left - 1, l - 1, -1):
            v = A[i]
            b = v >> 9
            c = count[v] = count[v] + 1
            product[b] = product[b] * inv[c] % 998244353
        for i in range(right, r):
            v = A[i]
            b = v >> 9
            c = count[v] = count[v] + 1
            product[b] = product[b] * inv[c] % 998244353
        for i in range(left, l):
            v = A[i]
            b = v >> 9
            c = count[v]
            count[v] = c - 1
            product[b] = product[b] * c % 998244353
        for i in range(r, right):
            v = A[i]
            b = v >> 9
            c = count[v]
            count[v] = c - 1
            product[b] = product[b] * c % 998244353
        left, right = l, r
        y = 1
        b = x >> 9
        for i in range(b):
            y = y * product[i] % 998244353
        for v in range(b << 9, x):
            c = count[v]
            if c > 1:
                y = y * inv_fact[c] % 998244353
        ans[q] = y * fact[below[q]] % 998244353
    print("\n".join(map(str, ans)))


main()
```

計算量：O(N √Q + Q √N)

## 間違えやすいところ

- 積の割り算は、先に作った逆元の表を使います。毎回 `pow` を使うと間に合いません。
- PyPy では、`MOD` という変数より、数字 `998244353` を直接書いた方が、割り算が速くなります。

## 覚えておきたいこと

区間の中の値ごとの個数が必要なときは **Mo の方法**。「X 未満」を加えるときは、値の平方分割で O(1) の更新にする。
