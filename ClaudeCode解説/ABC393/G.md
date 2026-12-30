# ABC393 G - Unevenness

[問題ページ](https://atcoder.jp/contests/abc393/tasks/abc393_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：高さごとの最小カットと、コストの直線での混ぜ合わせ**

## 問題の要約

N×N のマスに 0〜10 の整数があります。合計 P/Q 以下のコストで数を変え（1 変えるのにコスト 1、小数でもよい）、「隣り合うマスの差の合計 U」を最小にしてください。U と、変えた後の数を出力します。

- N ≤ 10、P, Q ≤ 10^12

## 考え方

### コストに値段を付ける

「コスト C 以下で U を最小」のかわりに、値段 λ を決めて、

```
U + λ × （コスト）
```

を最小にする問題を考えます。λ を大きくするとコストの小さい答えが、小さくするとコストの大きい答えが出ます。

### 高さごとに分ける

マスの値が t 以上かどうかを、`t = 1, …, 10` で別々に考えると、差も、変えた量も、t ごとの 0/1 の問題の合計になります。t ごとに、「マスを2つの組に分ける」**最小カット**です。

- 隣同士が違う組なら、1
- 元の「A が t 以上か」と違う組なら、λ

流せるだけ流した後、始点から行ける範囲（一番小さいカット）を選ぶと、t が大きいほど範囲がせまくなり、ちゃんと1つの表にまとまります。

### 直線で混ぜる

(コスト, U) を平面の点と見ると、答えのグラフは、整数の点を結んだ、下にふくらんだ折れ線です。使えるコスト C = P/Q が、点 p1 と p2 の間にあるとき、

1. λ を、p1 と p2 を結ぶ直線の傾きにして、最小の問題を解く
2. 直線より下に新しい点が出たら、C がある側と入れかえて、くり返す
3. 出なければ、p1 と p2 は同じ折れ線の上。2つの答えの表を、C の割合で**混ぜる**と、それが最善

最初の2点は、何もしない（コスト 0）と、全部を中央値にする（U = 0）です。

答えはとても正確に出す必要があるので、最後まで**分数**（整数の割り算）で計算し、小数に直すのは出力のときだけにします。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2 1 2
1 2
3 5
```

出力
```text
（省略）
```

5 を 4.5 にすると、差の合計は 8 から 7 に減ります。

## コード

```python
import sys
from fractions import Fraction


def main():
    data = list(map(int, sys.stdin.read().split()))
    N, P, Q = data[:3]
    A = data[3:]
    n = N * N
    pairs = []
    for i in range(N):
        for j in range(N):
            if j + 1 < N:
                pairs.append((i * N + j, i * N + j + 1))
            if i + 1 < N:
                pairs.append((i * N + j, i * N + j + N))

    def point(B):  # (コスト, U)
        return sum(abs(a - b) for a, b in zip(A, B)), sum(abs(B[u] - B[v]) for u, v in pairs)

    def cut(t, edge, move):  # 隣が違うと edge、元と違うと move。値が t 以上の組を返す
        s, g = n, n + 1
        to, cap = [], []
        graph = [[] for _ in range(n + 2)]

        def add(u, v, c, d):
            graph[u].append(len(to))
            to.append(v)
            cap.append(c)
            graph[v].append(len(to))
            to.append(u)
            cap.append(d)

        for u, v in pairs:
            add(u, v, edge, edge)
        for v in range(n):
            if A[v] >= t:
                add(s, v, move, 0)
            else:
                add(v, g, move, 0)
        while True:  # Dinic 法
            level = [-1] * (n + 2)
            level[s] = 0
            queue = [s]
            for v in queue:
                for e in graph[v]:
                    if cap[e] and level[to[e]] < 0:
                        level[to[e]] = level[v] + 1
                        queue.append(to[e])
            if level[g] < 0:
                return [level[v] >= 0 for v in range(n)]
            pointer = [0] * (n + 2)
            path = []
            v = s
            while True:
                if v == g:
                    f = min(cap[e] for e in path)
                    for e in path:
                        cap[e] -= f
                        cap[e ^ 1] += f
                    path = []
                    v = s
                    continue
                while pointer[v] < len(graph[v]):
                    e = graph[v][pointer[v]]
                    if cap[e] and level[to[e]] == level[v] + 1:
                        break
                    pointer[v] += 1
                else:
                    if v == s:
                        break
                    level[v] = -1
                    v = to[path.pop() ^ 1]
                    continue
                path.append(e)
                v = to[e]

    left = A
    right = [sorted(A)[n // 2]] * n
    if point(right)[0] * Q <= P:
        x, answer = Fraction(0), right
        value = Fraction(0)
    else:
        while True:
            c1, u1 = point(left)
            c2, u2 = point(right)
            # λ = (u1 - u2) / (c2 - c1)。両方に c2 - c1 を掛けて整数にする
            edge, move = c2 - c1, u1 - u2
            if move == 0:
                break
            B = [0] * n
            for t in range(1, 11):
                for v, inside in enumerate(cut(t, edge, move)):
                    B[v] += inside
            c, u = point(B)
            if u * edge + c * move >= u1 * edge + c1 * move:
                break
            if c * Q <= P:
                left = B
            else:
                right = B
        x = (Fraction(P, Q) - c1) / (c2 - c1)
        value = u1 + (u2 - u1) * x
        answer = [a + (b - a) * x for a, b in zip(left, right)]

    def show(x):  # 分数を、小数点の下 30 桁まで書く
        x = Fraction(x)
        whole = x.numerator * 10**30 // x.denominator
        return f"{whole // 10**30}.{whole % 10**30:030d}"

    print(show(value))
    for i in range(N):
        print(*map(show, answer[i * N:(i + 1) * N]))


main()
```

計算量：最小カット（100 頂点）を、10 × 数回〜数十回

## 間違えやすいところ

- 小数で計算すると、U の誤差の条件（2^−51）を満たせません。

## 覚えておきたいこと

「コスト以下で最小」は、**値段 λ を付けて解き、2つの答えを直線で混ぜる**。差の絶対値は、高さごとの最小カットに分ける。
