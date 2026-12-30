# ABC201 E - Xor Distances

[問題ページ](https://atcoder.jp/contests/abc201/tasks/abc201_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：根からのXORとビットごと**

## 問題の要約

木の辺に重みがあります。2頂点の距離を「道の辺の重みの XOR」とします。全部の組の距離の合計を求めてください（mod 10^9+7）。

- N ≤ 2×10^5、重み < 2^60

## 考え方

### 根からの XOR

頂点 1 から v までの XOR を `d[v]` とします。u と v の道の XOR は `d[u] xor d[v]` です（共通の部分は2回 XOR して消える）。

だから、「N 個の数 d の、全部のペアの XOR の合計」を求める問題になります。

### ビットごとに数える

XOR は、ビットごとに独立しています。k 番目のビットが 1 の数が c 個あるとき、XOR のこのビットが 1 になるのは、1 と 0 の組なので `c × (N − c)` 組です。

これに `2^k` を掛けて、60個のビットについて足します。

## 小さい例で確認

入力
```text
3
1 2 1
1 3 1
```

出力
```text
2
```

d = 0, 1, 1。1 と 0 の組は2つで、合計2です。

## コード

```python
import sys
import numpy as np
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    u, v, w = map(int, input().split())
    graph[u].append((v, w))
    graph[v].append((u, w))

d = [-1] * (N + 1)
d[1] = 0
stack = [1]
while stack:
    v = stack.pop()
    for to, w in graph[v]:
        if d[to] < 0:
            d[to] = d[v] ^ w
            stack.append(to)

D = np.array(d[1:], dtype=np.int64)
ans = 0
for k in range(60):
    ones = int(((D >> k) & 1).sum())
    ans += ones * (N - ones) << k
print(ans % (10**9 + 7))
```

計算量：O(60N)

## 間違えやすいところ

- 普通の距離と違って、XOR では共通の部分を引く必要がありません。

## 覚えておきたいこと

XOR の合計は、**ビットごとに「1 の数 × 0 の数」**。
