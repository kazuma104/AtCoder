# ABC467 G - Many Sweets Problem

[問題ページ](https://atcoder.jp/contests/abc467/tasks/abc467_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：値の桁で下りる木に、更新できる累積和を乗せる**

## 問題の要約

数列 A があります。クエリごとに、「A_c を x に変える。その後、A_l 〜 A_r からいくつか選んで合計を k 以上にする、最小の個数」を答えてください（できなければ −1）。

- N, Q ≤ 10^5

## 考え方

個数を少なくするには、**大きい順**に選びます。だから、「区間の中で、大きい順に何個足せば k 以上になるか」を求める問題です。

### ウェーブレット行列

更新で入る値も、先に全部集めます。「(場所, 値)」の組を**場所の順**に並べ、値には、大きい順の番号を付けます。番号の上の桁から順に、

- 桁が 0（大きい方の半分）のものを前に、1 のものを後ろに、順番を変えずに分ける

ことをくり返します。すると、場所の区間は、どの段でも続いた区間のままです。

### 質問

上の段から下ります。区間の中の、大きい方の半分の合計が、

- k 以上なら、大きい方の半分に下りる
- k より小さいなら、全部使う（k から引き、個数を足す）。小さい方の半分に下りる

一番下で、最後の1個にたどりつきます。

### 更新

段ごとに、大きい方の半分のための **BIT** を持てば、「使っている / いない」を切りかえられます。

BIT には、合計と個数の両方が必要です。`（値 − 5×10^8） × 2^17 + 1` という1つの数にまとめておくと、64 ビットに収まり、1回の計算で両方が求まります。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4 2
5 1 3 2
2 4 1 4 9
3 1 3 4 4
```

出力
```text
2
-1
```

1 回目の後は (5, 4, 3, 2) で、5 + 4 = 9 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    p = 2 + N
    total = N + Q
    # 場所の順に並べた組。at[i] = 場所 i の組の始まり
    count = [1] * (N + 1)
    for q in range(p, p + 5 * Q, 5):
        count[data[q] - 1] += 1
    at = [0] * (N + 2)
    for i in range(N):
        at[i + 1] = at[i] + count[i]
    value = [0] * total
    last = at[:N]  # 場所ごとの、今使っている組
    for i in range(N):
        value[at[i]] = data[2 + i]
    follow = at[:N]
    for q in range(p, p + 5 * Q, 5):
        c = data[q] - 1
        follow[c] += 1
        value[follow[c]] = data[q + 1]
    order = sorted([(-v << 20) + i for i, v in enumerate(value)])
    rank = [0] * total
    for k, x in enumerate(order):
        rank[x & 1048575] = k
    big = [value[x & 1048575] for x in order]

    HALF = 500000000
    height = max(1, (total - 1).bit_length())
    before = []  # 段ごとの、「前から i 個のうち桁が 0 の個数」
    zeros = []
    bits = []
    line = rank
    alive = [False] * total  # 今使っている組か
    for i in last:
        alive[i] = True
    used = alive
    for h in range(height - 1, -1, -1):
        c = [0] * (total + 1)
        first, second, u1, u2 = [], [], [], []
        k = 0
        for i in range(total):
            x = line[i]
            if x >> h & 1:
                second.append(x)
                u2.append(used[i])
            else:
                first.append(x)
                u1.append(used[i])
                k += 1
            c[i + 1] = k
        bit = [0] * (k + 1)
        for i in range(k):
            if u1[i]:
                bit[i + 1] += ((big[first[i]] - HALF) << 17) + 1
            j = (i + 1) + ((i + 1) & -(i + 1))
            if j <= k:
                bit[j] += bit[i + 1]
        before.append(c)
        zeros.append(k)
        bits.append(bit)
        line = first + second
        used = u1 + u2

    def change(i, sign):  # 組 i を使う（1）、使わない（-1）
        w = (((value[i] - HALF) << 17) + 1) * sign
        for h in range(height):
            c = before[h]
            z = zeros[h]
            if c[i + 1] > c[i]:
                i = c[i]
                bit = bits[h]
                j = i + 1
                while j <= z:
                    bit[j] += w
                    j += j & -j
            else:
                i += z - c[i]

    out = []
    for q in range(p, p + 5 * Q, 5):
        c = data[q] - 1
        change(last[c], -1)
        alive[last[c]] = False
        last[c] += 1
        change(last[c], 1)
        alive[last[c]] = True
        l, r, k = at[data[q + 2] - 1], at[data[q + 3]], data[q + 4]
        number = 0
        leaf = 0
        for h in range(height):
            c = before[h]
            a, b = c[l], c[r]
            bit = bits[h]
            w = 0
            j = b
            while j > a:
                w += bit[j]
                j &= j - 1
            i = a
            while i > j:
                w -= bit[i]
                i &= i - 1
            n = w & 131071
            s = (w >> 17) + n * HALF
            if s >= k:
                l, r = a, b
                leaf = leaf * 2
            else:
                k -= s
                number += n
                z = zeros[h]
                l += z - a
                r += z - b
                leaf = leaf * 2 + 1
        # 最後の 1 個が、区間の中で使われているか
        if l < r and alive[order[leaf] & 1048575] and big[leaf] >= k:
            out.append(number + 1)
        else:
            out.append(-1)
    print("\n".join(map(str, out)))


main()
```

計算量：O((N + Q) log² (N + Q))

## 間違えやすいところ

- 同じ値が何個もあるときのため、番号は全部違うものにします。

## 覚えておきたいこと

「大きい順に合計が k 以上」は、**値の桁ごとに分けた木を下りる**。更新は、先に全部の値を集めてから。
