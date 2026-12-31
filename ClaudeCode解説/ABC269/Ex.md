# ABC269 Ex - Antichain

[問題ページ](https://atcoder.jp/contests/abc269/tasks/abc269_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：重い道に分けて、多項式を分割統治で合成する**

## 問題の要約

根付き木の頂点の集合で、どの2つも「先祖と子孫」の関係にないものを選びます。K = 1〜N 個の選び方の数を、それぞれ求めてください（mod 998244353）。

- N ≤ 2×10^5

## 考え方

### 多項式で表す

`f_v(x)` = v の部分木で k 個選ぶ方法の数を x^k の係数にした多項式、とします。v を選ぶと、部分木のほかの頂点は選べません。

```
f_v = x + (子の f を全部掛けたもの)
```

そのまま計算すると、一直線の木では長い掛け算が N 回必要になります。

### 重い道に分ける（HL 分解）

それぞれの頂点から、部分木が一番大きい子へつないでいくと、木がいくつかの「重い道」に分かれます。道の外の子（軽い子）の f を全部掛けたものを L とすると、道の上では、

```
f = x + L₁ × (x + L₂ × (x + L₃ × …))
```

### 分割統治

「g を入れると `P × g + S` になる」という形は、続けて行っても同じ形です。

```
P₁ × (P₂ g + S₂) + S₁ = (P₁P₂) g + (P₁S₂ + S₁)
```

だから、道を半分ずつに分けて (P, S) をまとめていけば、掛け算の長さがそろい、速く計算できます。

軽い辺は、どの頂点からも log N 本以下なので、全体は O(N log³ N) です。短い掛け算はそのまま、長い掛け算は numpy の FFT を使います。

## 小さい例で確認

入力
```text
4
1 2 1
```

出力
```text
4
2
0
0
```

2個選べるのは {2,4} と {3,4} です。

## コード

```python
import sys
import numpy as np

MOD = 998244353


def convolve(f, g):
    n, m = len(f), len(g)
    if min(n, m) == 1:  # 数を掛けるだけ
        if n > m:
            f, g = g, f
        c = int(f[0])
        if c == 1:
            return g
        return [c * x % MOD for x in g] if isinstance(g, list) else g * c % MOD
    if min(n, m) <= 8 and n + m <= 80 or n + m <= 40:
        if n > m:
            f, g = g, f
        f = [int(x) for x in f]
        g = [int(x) for x in g]
        result = [0] * (n + m - 1)
        for i, a in enumerate(f):
            for j, b in enumerate(g, i):
                result[j] += a * b
        return [x % MOD for x in result]
    f = np.array(f, dtype=np.int64)
    g = np.array(g, dtype=np.int64)
    total = n + m - 1
    size = 1 << (total - 1).bit_length()
    f1, f2 = np.fft.rfft(np.stack([f >> 15, f & 32767]), size)
    g1, g2 = np.fft.rfft(np.stack([g >> 15, g & 32767]), size)
    h = np.fft.irfft(np.stack([f1 * g1, f1 * g2 + f2 * g1, f2 * g2]), size)[:, :total]
    a, b, c = np.rint(h).astype(np.int64) % MOD
    return (((a << 15) + b) % MOD * 32768 + c) % MOD


def add(f, g):
    if len(f) < len(g):
        f, g = g, f
    if isinstance(f, list):
        h = f[:]
        for i, x in enumerate(g):
            h[i] = (h[i] + int(x)) % MOD
        return h
    h = f.copy()
    h[:len(g)] += np.array(g, dtype=np.int64)
    return h % MOD


def product(polys):  # 全部掛ける
    if not polys:
        return [1]
    while len(polys) > 1:
        polys.sort(key=len)
        n = len(polys)
        following = [convolve(polys[i], polys[i + 1]) for i in range(0, n - 1, 2)]
        if n % 2:
            following.append(polys[-1])
        polys = following
    return polys[0]


def main():
    N, *P = map(int, sys.stdin.buffer.read().split())
    parent = [0, 0] + P
    size = [1] * (N + 1)
    heavy = [0] * (N + 1)  # 一番大きい子
    for v in range(N, 1, -1):
        p = parent[v]
        size[p] += size[v]
        if heavy[p] == 0 or size[v] > size[heavy[p]]:
            heavy[p] = v
    light = [[] for _ in range(N + 1)]  # 軽い子の多項式
    for top in range(N, 0, -1):
        if top != 1 and heavy[parent[top]] == top:
            continue  # 道の途中の頂点
        path = []
        v = top
        while v:
            path.append((product(light[v]), [0, 1]))
            light[v] = []
            v = heavy[v]

        # 半分ずつまとめる
        while len(path) > 1:
            n = len(path)
            following = []
            for i in range(0, n - 1, 2):
                (p1, s1), (p2, s2) = path[i], path[i + 1]
                following.append((convolve(p1, p2), add(convolve(p1, s2), s1)))
            if n % 2:
                following.append(path[-1])
            path = following
        f = add(*path[0])  # 一番下は g = 1
        if top == 1:
            answer = [int(x) for x in f] + [0] * (N + 1)
            print("\n".join(map(str, answer[1:N + 1])))
        else:
            light[parent[top]].append(f)


main()
```

計算量：O(N log³ N)

## 間違えやすいところ

- 何も選ばない（K = 0）の1通りは、答えに入れません。

## 覚えておきたいこと

木の上の多項式の DP は、**重い道に分けて、道の上を分割統治**する。
