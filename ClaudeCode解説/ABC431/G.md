# ABC431 G - One Time Swap 2

[問題ページ](https://atcoder.jp/contests/abc431/tasks/abc431_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：小さくなる交換、同じ、大きくなる交換に分ける**

## 問題の要約

数列 A の l 番目と r 番目を交換した列（l < r）を全部、辞書順に並べます。k 番目の列になる (l, r) を、Q 回答えてください（どれでもよい）。

- N, Q ≤ 2×10^5

## 考え方

交換を3つに分けます。

### 1. A_r < A_l（もとより小さくなる）

最初に変わるのは l 番目で、そこが小さくなります。だから、**l が小さいほど**辞書順で前です。l が同じなら、A_r が小さい方が前。A_r も同じなら、r 番目に大きい A_l が来るのが遅い方がよいので、**r が大きい方**が前です。

### 2. A_r = A_l（変わらない）

どれも同じ列なので、同じ値の組を1つ見つけて、いつもそれを答えればよいです。

### 3. A_r > A_l（もとより大きくなる）

逆に、**l が大きいほど**前です。l が同じなら A_r の小さい順、それも同じなら **r が小さい方**が前です。

### 求め方

l ごとに、「l より右で、A_l より小さい数」と「A_l 以下の数」の個数を **BIT** で数え、累積和を作ります。k から、二分探索で l と「その中の何番目か」が決まります。

次に、質問を l ごとにまとめ、l を右から左へ動かしながら、r を BIT に入れていきます。BIT は、1 では「(A の小さい順, r の大きい順)」、3 では「(A の小さい順, r の小さい順)」の番号で作ると、「何番目か」を BIT の二分探索で見つけられます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 3
2 1 3
1
2
3
```

出力
```text
1 2
2 3
1 3
```

(1,2,3), (2,3,1), (3,1,2) の順です。

## コード

```python
import sys
from bisect import bisect_left


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = data[2:2 + N]
    first = [0] * (N + 2)  # first[v] = 値が v より小さいものの個数
    for a in A:
        first[a + 1] += 1
    for v in range(1, N + 2):
        first[v] += first[v - 1]
    # 値の小さい順。同じ値なら、order1 は右から、order2 は左から
    order1 = sorted(range(N - 1, -1, -1), key=A.__getitem__)
    order2 = sorted(range(N), key=A.__getitem__)
    rank1, rank2 = [0] * N, [0] * N
    for i in range(N):
        rank1[order1[i]] = i + 1
        rank2[order2[i]] = i + 1

    def add(bit, i):
        while i <= N:
            bit[i] += 1
            i += i & -i

    def count(bit, i):
        s = 0
        while i:
            s += bit[i]
            i &= i - 1
        return s

    top = 1 << N.bit_length()

    def kth(bit, k):  # k 番目（1 から）のものの番号（0 から）
        i = 0
        step = top
        while step:
            j = i + step
            if j <= N and bit[j] < k:
                i = j
                k -= bit[j]
            step >>= 1
        return i

    bit = [0] * (N + 1)
    less = [0] * N
    upto = [0] * N
    for l in range(N - 1, -1, -1):
        less[l] = count(bit, first[A[l]])
        upto[l] = count(bit, first[A[l] + 1])
        add(bit, rank1[l])
    total1 = [0]  # l の小さい順の累積和
    for l in range(N):
        total1.append(total1[-1] + less[l])
    total3 = [0]  # l の大きい順の累積和
    for l in range(N - 1, -1, -1):
        total3.append(total3[-1] + (N - 1 - l) - upto[l])
    equal = N * (N - 1) // 2 - total1[-1] - total3[-1]
    pair = ""
    for i in range(N - 1):
        a, b = order2[i], order2[i + 1]
        if A[a] == A[b]:
            pair = f"{a + 1} {b + 1}"
            break
    ans = [pair] * Q
    ask = [[] for _ in range(N)]
    for q in range(Q):
        k = data[2 + N + q]
        if k <= total1[-1]:
            i = bisect_left(total1, k)
            ask[i - 1].append((1, k - total1[i - 1], q))
        elif k > total1[-1] + equal:
            k -= total1[-1] + equal
            i = bisect_left(total3, k)
            l = N - i
            ask[l].append((3, k - total3[i - 1] + upto[l], q))
    bit1 = [0] * (N + 1)
    bit2 = [0] * (N + 1)
    for l in range(N - 1, -1, -1):
        for kind, k, q in ask[l]:
            if kind == 1:
                r = order1[kth(bit1, k)]
            else:
                r = order2[kth(bit2, k)]
            ans[q] = f"{l + 1} {r + 1}"
        add(bit1, rank1[l])
        add(bit2, rank2[l])
    print("\n".join(ans))


main()
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 同じ値の A_r の間の順番は、1 と 3 で逆になります。

## 覚えておきたいこと

辞書順の k 番目は、**最初に変わる場所**でグループに分け、個数の累積和で絞る。
