# ABC430 G - Range Set Modifying Query

[問題ページ](https://atcoder.jp/contests/abc430/tasks/abc430_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：要素ごとに「入っている区間」の切れ目を持つ**

## 問題の要約

N 個の集合（最初は空）に、「S_L〜S_R に x を加える」「S_L〜S_R から x を除く」「S_L〜S_R の要素数の最大と、その個数を答える」を Q 回行ってください。

- N, Q ≤ 3×10^5、x ≤ 60

## 考え方

必要なのは、集合の中身ではなく**要素数**です。「要素数の列」に対して、区間に 1 を足す・引く、区間の最大と個数を求める、という**セグメント木**を使います。

むずかしいのは、x がもう入っている集合には、足してはいけないことです。

### 要素ごとに、切れ目を持つ

x ごとに、集合の列を「x が入っている区間」「入っていない区間」に分け、その**切れ目**を覚えておきます。

[L, R] に x を加えるときは、その中の区間を左から順に見て、「入っていない区間」だけに 1 を足します。終わると、[L, R] の中は1つの区間にまとまり、間の切れ目は全部消えます。

1回の操作で増える切れ目は、両はしの 2 つだけで、見た切れ目は消えます。だから、見る区間の数は、全部合わせても Q の数倍です。

### 次の切れ目を探す

切れ目のある場所をビットで表し、32 個ずつまとめて「この中に切れ目があるか」を上の段に持ちます（段は 4 つ）。すると、「場所 p 以後の、最初の切れ目」が、数回の計算で見つかります。

### セグメント木

区間ごとに「最大」と「個数」を持ちます。`最大 × 2^20 + 個数` の1つの整数にすると速くなります。足し算は、「この区間全体に足した数」`lazy` として、その場所に残したままにします（下へは伝えず、上へ登るときに足す）。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4 5
1 1 3 5
1 2 4 7
3 1 4
2 2 2 5
3 1 3
```

出力
```text
2 2
2 1
```

最後は {5}, {7}, {5,7}, {7} になります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]

    # セグメント木（集合 1〜N を、葉 size + 1 〜 size + N に置く）
    size = 1
    while size < N + 2:
        size *= 2
    ONE = 1 << 20
    LOW = -(1 << 60)
    best = [LOW] * (2 * size)
    lazy = [0] * (2 * size)
    for i in range(1, N + 1):
        best[size + i] = 1  # 最大 0、個数 1

    def join(x, y):
        if x >> 20 == y >> 20:
            return x + (y & ONE - 1)
        return x if x > y else y

    for v in range(size - 1, 0, -1):
        best[v] = join(best[2 * v], best[2 * v + 1])

    def add(l, r, z):  # l 以上 r 以下の集合の要素数に足す
        l += size - 1
        r += size + 1
        while l ^ r != 1:
            if l & 1 == 0:
                best[l ^ 1] += z
                lazy[l ^ 1] += z
            if r & 1:
                best[r ^ 1] += z
                lazy[r ^ 1] += z
            l >>= 1
            r >>= 1
            best[l] = join(best[2 * l], best[2 * l + 1]) + lazy[l]
            best[r] = join(best[2 * r], best[2 * r + 1]) + lazy[r]
        while l > 1:
            l >>= 1
            best[l] = join(best[2 * l], best[2 * l + 1]) + lazy[l]

    def ask(l, r):
        l += size - 1
        r += size + 1
        a = b = LOW
        while l ^ r != 1:
            if l & 1 == 0:
                a = join(a, best[l ^ 1])
            if r & 1:
                b = join(b, best[r ^ 1])
            l >>= 1
            r >>= 1
            a += lazy[l]
            b += lazy[r]
        a = join(a, b)
        while l > 1:
            l >>= 1
            a += lazy[l]
        return a

    # 切れ目の場所。段ごとに 32 個のビットを 1 つの整数にまとめる
    width = N + 2
    words = [(width >> 5) + 1, (width >> 10) + 1, (width >> 15) + 1, 1]
    bits = [[0] * (61 * w) for w in words]
    before = [bytearray(width) for _ in range(61)]  # 切れ目のすぐ左に、x があるか

    def put(x, p):
        for h in range(4):
            bits[h][x * words[h] + (p >> 5)] |= 1 << (p & 31)
            p >>= 5

    def remove(x, p):
        for h in range(4):
            k = x * words[h] + (p >> 5)
            bits[h][k] &= ~(1 << (p & 31))
            if bits[h][k]:
                return
            p >>= 5

    def find(x, p):  # p 以上の、最初の切れ目（N + 1 には必ずある）
        h = 0
        while True:
            w = bits[h][x * words[h] + (p >> 5)] >> (p & 31)
            if w:
                break
            p = (p >> 5) + 1
            h += 1
        p += (w & -w).bit_length() - 1
        while h:
            h -= 1
            w = bits[h][x * words[h] + p]
            p = p << 5 | (w & -w).bit_length() - 1
        return p

    for x in range(1, 61):
        put(x, N + 1)
    out = []
    p = 2
    for _ in range(Q):
        kind, l, r = data[p], data[p + 1], data[p + 2]
        if kind == 3:
            p += 3
            a = ask(l, r)
            out.append(f"{a >> 20} {a & ONE - 1}")
            continue
        x = data[p + 3]
        p += 4
        r += 1  # 右はしの次
        want = 2 - kind  # 1 なら入れる、0 なら除く
        z = ONE if want else -ONE
        state = before[x]
        left_cut = find(x, l) == l
        i = l
        while i < r:
            j = find(x, i + 1)  # i から j の手前までは、同じ状態
            now = state[j]
            if i == l:
                left = 1 - now if left_cut else now  # l のすぐ左の状態
            if now != want:
                add(i, min(j, r) - 1, z)
            if j < r:
                remove(x, j)
            i = j
        # r の切れ目
        if j > r:
            if now != want:
                put(x, r)
                state[r] = want
        else:
            state[r] = want
            if now != want and r <= N:
                remove(x, r)
        # l の切れ目
        if l > 1 and left != want:
            put(x, l)
            state[l] = left
        elif left_cut:
            remove(x, l)
    print("\n".join(out))


main()
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 切れ目の右と左は、いつも状態が違います。操作の後、同じ状態になった切れ目は消します。

## 覚えておきたいこと

「まだ入っていない所だけに足す」は、**状態の切れ目**を持つ。見た切れ目が消えるので、全体の回数は少ない。
