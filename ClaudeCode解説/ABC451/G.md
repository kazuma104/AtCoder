# ABC451 G - Minimum XOR Walk

[問題ページ](https://atcoder.jp/contests/abc451/tasks/abc451_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：輪の XOR の基底で小さくしてから、組を数える**

## 問題の要約

辺に重みのあるグラフで、頂点 x から y への道（同じ辺を何回通ってもよい）の重みの XOR の最小が、K 以下になる組 (x, y) の個数を求めてください（N、M の合計は 2×10^5 以下）。

## 考え方

### 道の XOR

頂点 1 からの XOR を `d[v]` とします（全域木の上で計算する）。x から y への道の XOR は、`d[x] ^ d[y]` に、好きな**輪の XOR** をいくつか加えたものです。輪は、全域木にない辺 (u, v, w) ごとの `d[u] ^ d[v] ^ w` から全部作れます。

### 一番小さくする

輪の XOR から、**基底**（掃き出し法で作った、一番上のビットが違うもの）を作ります。30 個以下です。

基底を使って、`d[v]` をできるだけ小さくしておきます。このとき、基底の一番上のビットは、どの d[v] でも全部 0 です。だから、`d[x] ^ d[y]` でも 0 で、これがもう**最小**です。

### XOR が K 以下の組を数える

`a ^ b ≤ K` は、「K と等しい」か、「あるビット i より上が K と同じで、ビット i が K は 1、a ^ b は 0」のどちらかです。K のビット i が 1 のところごとに、

```
(a >> i) ^ (b >> i) = (K >> i) ^ 1
```

となる組を、辞書で数えます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
1
3 3 1
1 2 1
2 3 2
1 3 0
```

出力
```text
3
```

輪の XOR は 3 です。(1,2) は 1、(2,3) は 2 ^ 3 = 1、(1,3) は 0 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        N, M, K = data[p], data[p + 1], data[p + 2]
        p += 3
        graph = [[] for _ in range(N + 1)]
        for i in range(p, p + 3 * M, 3):
            u, v, w = data[i], data[i + 1], data[i + 2]
            graph[u].append((v, w))
            graph[v].append((u, w))
        d = [-1] * (N + 1)
        d[1] = 0
        order = [1]
        for v in order:
            for u, w in graph[v]:
                if d[u] < 0:
                    d[u] = d[v] ^ w
                    order.append(u)
        base = []
        for i in range(p, p + 3 * M, 3):
            x = d[data[i]] ^ d[data[i + 1]] ^ data[i + 2]
            for b in base:
                if x ^ b < x:
                    x ^= b
            if x:
                base.append(x)
        p += 3 * M
        base.sort(reverse=True)
        count = {}
        for v in range(1, N + 1):
            x = d[v]
            for b in base:
                if x ^ b < x:
                    x ^= b
            count[x] = count.get(x, 0) + 1
        ans = 0  # 順番を区別した組の個数
        for x, c in count.items():
            ans += c * count.get(x ^ K, 0)
        while K:
            if K & 1:  # このビットで初めて小さくなる組
                for x, c in count.items():
                    ans += c * count.get(x ^ K ^ 1, 0)
            K >>= 1
            if K:
                half = {}
                for x, c in count.items():
                    half[x >> 1] = half.get(x >> 1, 0) + c
                count = half
        out.append((ans - N) // 2)  # 自分自身との組（XOR は 0）を除く
    print("\n".join(map(str, out)))


main()
```

計算量：O((N + M) × 30)

## 間違えやすいところ

- 自分自身との組は、XOR が 0 なので、いつも K 以下に入っています。

## 覚えておきたいこと

グラフの XOR の道は、**根からの XOR + 輪の基底**。基底で小さくした値同士の XOR は、そのまま最小になる。
