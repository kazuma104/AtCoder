# ABC465 G - Sum of Mex of Mod of Linear

[問題ページ](https://atcoder.jp/contests/abc465/tasks/abc465_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：続いた部分の長さと、床関数の和**

## 問題の要約

数列 A があり、1 つの値を変える更新を Q 回行います。毎回、k = 0〜K−1 について、「`(C k + A_i) mod M` の全部に含まれない、最小の 0 以上の整数（mex）」を合計した値を答えてください。

- N, Q ≤ 2×10^5、M, K ≤ 10^9

## 考え方

### mex を言いかえる

0〜M−1 を**輪**に並べます。全部の A に `C k` を足して回す代わりに、出発点の方を逆に回します。k のときの mex は、「場所 `v_k = −C k mod M` から始めて、A に含まれる値が、いくつ続いているか」です。

### 値 x が1つ増えたとき

x のすぐ左に、続いた部分が l 個（`x − l 〜 x − 1`）、すぐ右に r 個続いているとします。x が入ると、`x − l 〜 x` から始まるものは、続く長さがどれも **`r + 1` 増えます**。だから、合計の変化は、

```
(r + 1) × （v_k が x − l 〜 x に入る k の個数）
```

減ったときは、その逆です。

### k の個数

「`(u k + w) mod M` が n より小さい」ものの個数は、

```
Σ_k ⌊(u k + w) ÷ M⌋ − Σ_k ⌊(u k + w − n) ÷ M⌋
```

で、**床関数の和**なので、互除法と同じ速さで計算できます。

### 続いた長さ

出てくる値を全部先に集めて並べ、「A にない値」にしるしを付けておきます。右にある次のしるし（または、値が続かない所）までが r です。しるしは、60 個ずつまとめた整数の木で持つと、速く見つかります。輪なので、M − 1 の次は 0 です。

### 全部の値がそろうとき

0〜M−1 が全部あるときは、どの mex も M です。このときは答えを `K × M` とし、値が x 1つだけ減ったら、合計を `Σ ((x + C k) mod M)` で計算し直します。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2 5 2 3
0 1
2
2 2
1 1
```

出力
```text
1
2
```

最初の更新の後、A = (0, 2) です。k = 0 は mex 1、k = 1 は (2, 4) で 0、k = 2 は (4, 1) で 0 です。

## コード

```python
import sys


def floor_sum(n, m, a, b):  # Σ_{k=0}^{n-1} floor((a k + b) / m)（a, b は 0 以上）
    ans = 0
    while True:
        ans += n * (n - 1) // 2 * (a // m) + n * (b // m)
        a %= m
        b %= m
        top = a * n + b
        if top < m:
            return ans
        n, b = top // m, top % m
        a, m = m, a


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, C, K = data[:4]
    A = data[4:4 + N]
    Q = data[4 + N]
    queries = data[5 + N:]
    values = sorted(set(A) | set(queries[1::2]))
    n = len(values)
    index = {x: i for i, x in enumerate(values)}
    round_trip = values[0] == 0 and values[-1] == M - 1  # 輪がつながるか
    # 値が続いている部分の、はしの番号
    head = list(range(n))
    tail = list(range(n))
    for i in range(1, n):
        if values[i] == values[i - 1] + 1:
            head[i] = head[i - 1]
    for i in range(n - 2, -1, -1):
        if values[i] + 1 == values[i + 1]:
            tail[i] = tail[i + 1]

    # A にない値のしるし（番号 i は、場所 i + 1 に置く）
    levels = []
    k = n + 2
    while True:
        k = k // 60 + 1
        levels.append([0] * k)
        if k == 1:
            break

    def flip(i):
        for level in levels:
            i, r = i // 60, i % 60
            old = level[i]
            level[i] = old ^ (1 << r)
            if old != 0 and level[i] != 0:
                return

    def before(i):  # i より前の最後のしるし
        for h in range(len(levels)):
            i, r = i // 60, i % 60
            x = levels[h][i] & ((1 << r) - 1)
            if x:
                i = i * 60 + x.bit_length() - 1
                while h:
                    h -= 1
                    i = i * 60 + levels[h][i].bit_length() - 1
                return i

    def after(i):  # i より後の最初のしるし
        for h in range(len(levels)):
            i, r = i // 60, i % 60
            x = levels[h][i] >> r >> 1
            if x:
                i = i * 60 + r + (x & -x).bit_length()
                while h:
                    h -= 1
                    x = levels[h][i]
                    i = i * 60 + (x & -x).bit_length() - 1
                return i

    for i in range(n + 2):  # 0 と n + 1 は、はしのしるし
        flip(i)

    u = (M - C) % M

    def change(i):  # 番号 i の値がない状態での、入れたときの増え方
        b = min(after(i + 1) - 2, tail[i])
        r = b - i
        if b == n - 1 and round_trip:
            r += min(after(0) - 2, tail[0]) + 1
        a = max(before(i + 1), head[i])
        l = i - a
        if a == 0 and round_trip:
            l += n - max(before(n + 1), head[n - 1])
        # v_k - (x - l) が、輪の上で l + 1 より小さい k の個数
        w = (l - values[i]) % M + M
        c = floor_sum(K, M, u, w) - floor_sum(K, M, u, w - l - 1)
        return (r + 1) * c

    count = [0] * n
    kinds = 0
    total = 0

    def add(i):
        nonlocal kinds, total
        count[i] += 1
        if count[i] == 1:
            kinds += 1
            if kinds < M:
                total += change(i)
            flip(i + 1)

    def remove(i):
        nonlocal kinds, total
        count[i] -= 1
        if count[i] == 0:
            flip(i + 1)
            if kinds == M:
                x = values[i]
                total = C * (K * (K - 1) // 2) + x * K - M * floor_sum(K, M, C, x)
            else:
                total -= change(i)
            kinds -= 1

    for x in A:
        add(index[x])
    out = []
    for q in range(0, 2 * Q, 2):
        i, x = queries[q] - 1, queries[q + 1]
        remove(index[A[i]])
        A[i] = x
        add(index[x])
        out.append(K * M if kinds == M else total)
    print("\n".join(map(str, out)))


main()
```

計算量：O((N + Q) log M)

## 間違えやすいところ

- 同じ値がいくつもあるときは、個数が 0 と 1 の間で変わるときだけ処理します。

## 覚えておきたいこと

全体を回す問題は、**出発点を逆に回す**。1つ入れたときの変化は、左右の続いた長さだけで決まる。
