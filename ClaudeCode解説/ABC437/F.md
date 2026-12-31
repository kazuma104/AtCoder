# ABC437 F - Manhattan Christmas Tree 2

[問題ページ](https://atcoder.jp/contests/abc437/tasks/abc437_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：45 度回して、4つの最大と最小を持つ**

## 問題の要約

N 本の木が平面上にあります。「i 番目の木を (x, y) に移す」「L〜R 番目の木のうち、(x, y) からマンハッタン距離で一番遠いものまでの距離を答える」を Q 回行ってください。

- N, Q ≤ 2×10^5

## 考え方

マンハッタン距離は、`u = x + y`、`v = x − y` と置くと、

```
|x1 − x2| + |y1 − y2| = max( |u1 − u2|, |v1 − v2| )
```

になります。だから、一番遠い距離は、u と v について、それぞれ

- 区間の u の最大 − 自分の u
- 自分の u − 区間の u の最小

の大きい方を求め、その中の最大です。

必要なのは、区間の **u の最大・最小、v の最大・最小**の4つだけです。**セグメント木**で持ちます。最小は、「符号を逆にした最大」と考えれば、4つとも最大にできます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 3
0 0
2 3
-1 4
2 1 3 0 0
1 2 0 0
2 1 2 1 1
```

出力
```text
5
2
```

最初は (2, 3) も (−1, 4) も距離 5 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    size = 1
    while size < N:
        size *= 2
    LOW = -(1 << 60)
    T1, T2, T3, T4 = [[LOW] * (2 * size) for _ in range(4)]
    for i in range(N):
        x, y = data[2 + 2 * i], data[3 + 2 * i]
        T1[size + i] = x + y
        T2[size + i] = -x - y
        T3[size + i] = x - y
        T4[size + i] = y - x
    for v in range(size - 1, 0, -1):
        T1[v] = max(T1[2 * v], T1[2 * v + 1])
        T2[v] = max(T2[2 * v], T2[2 * v + 1])
        T3[v] = max(T3[2 * v], T3[2 * v + 1])
        T4[v] = max(T4[2 * v], T4[2 * v + 1])
    out = []
    p = 2 + 2 * N
    for _ in range(Q):
        if data[p] == 1:
            v, x, y = data[p + 1] - 1 + size, data[p + 2], data[p + 3]
            p += 4
            for T, w in ((T1, x + y), (T2, -x - y), (T3, x - y), (T4, y - x)):
                u = v
                T[u] = w
                while u > 1:
                    u >>= 1
                    T[u] = max(T[2 * u], T[2 * u + 1])
        else:
            l, r = data[p + 1] - 1 + size, data[p + 2] + size
            x, y = data[p + 3], data[p + 4]
            p += 5
            best = 0
            for T, w in ((T1, x + y), (T2, -x - y), (T3, x - y), (T4, y - x)):
                a, b = l, r
                m = LOW
                while a < b:
                    if a & 1:
                        m = max(m, T[a])
                        a += 1
                    if b & 1:
                        b -= 1
                        m = max(m, T[b])
                    a >>= 1
                    b >>= 1
                best = max(best, m - w)
            out.append(best)
    print("\n".join(map(str, out)))


main()
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- x と y を別々に考えて足すと、違う木の x と y を混ぜてしまいます。

## 覚えておきたいこと

マンハッタン距離の最大は、**45 度回して `x + y` と `x − y` の最大・最小**。
