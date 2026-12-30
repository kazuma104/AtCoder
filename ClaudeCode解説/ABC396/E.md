# ABC396 E - Min of Restricted Sum

[問題ページ](https://atcoder.jp/contests/abc396/tasks/abc396_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：つながった部分ごとに、ビットごとに選ぶ**

## 問題の要約

`A_{X_i} XOR A_{Y_i} = Z_i` という条件が M 個あります。全部を満たす、0 以上の整数の列 A のうち、合計が最小のものを1つ求めてください（なければ −1）。

- N ≤ 2×10^5、M ≤ 10^5、Z ≤ 10^9

## 考え方

条件を辺と考えて、グラフを作ります。つながった部分ごとに、1つの頂点の値を決めると、残りは全部決まります。

1. 部分ごとに、最初の頂点を 0 として、**幅優先探索**で他の値を求める。辺をたどって値が合わなければ、−1
2. 部分の全部の頂点に、同じ数 x を XOR しても、条件は満たされたまま。どの答えも、この形で表せる

だから、合計が最小になる x を選びます。XOR はビットごとに別々なので、ビットごとに、「そのビットが 1 の頂点が**半分より多い**なら、x のそのビットを 1 にする（反転する）」とすればよいです。

## 小さい例で確認

入力
```text
3 2
1 3 4
1 2 3
```

出力
```text
0 3 4
```

A_1 = 0 が一番よいです。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    graph = [[] for _ in range(N + 1)]
    for x, y, z in zip(data[2::3], data[3::3], data[4::3]):
        graph[x].append((y, z))
        graph[y].append((x, z))
    A = [-1] * (N + 1)
    for s in range(1, N + 1):
        if A[s] >= 0:
            continue
        A[s] = 0
        group = [s]
        for v in group:
            for u, z in graph[v]:
                if A[u] < 0:
                    A[u] = A[v] ^ z
                    group.append(u)
                elif A[u] != A[v] ^ z:
                    print(-1)
                    return
        if len(group) == 1:
            continue
        flip = 0
        values = [A[v] for v in group]
        for b in range(30):
            ones = sum([x >> b & 1 for x in values])
            if 2 * ones > len(group):
                flip |= 1 << b
        for v in group:
            A[v] ^= flip
    print(*A[1:])


main()
```

計算量：O((N + M) × 30)

## 間違えやすいところ

- 同じ頂点同士（X = Y）の条件は、Z が 0 でないと満たせません。

## 覚えておきたいこと

XOR の条件は、**1つ決めれば全部決まる**。最小にするときは、ビットごとに多数決で反転する。
