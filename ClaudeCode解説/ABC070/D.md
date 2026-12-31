# ABC070 D - Transit Tree Path

[問題ページ](https://atcoder.jp/contests/abc070/tasks/abc070_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：根からの距離**

## 問題の要約

木があります。「頂点 x から、頂点 K を通って、頂点 y へ行く最短の距離」を Q 回答えてください。

- N, Q ≤ 10^5

## 考え方

K を必ず通るので、距離は次のように2つに分けられます。

```
(x から K) + (K から y)
```

どちらも **K からの距離**です。K から木をたどって、全部の頂点への距離を1回だけ求めておけば、質問には足し算だけで答えられます。

## 小さい例で確認

入力
```text
4
1 2 3
2 3 4
2 4 5
2 2
1 3
3 4
```

出力
```text
7
9
```

頂点2からの距離は、1が3、3が4、4が5です。3+4 = 7、4+5 = 9 です。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b, c = map(int, input().split())
    graph[a].append((b, c))
    graph[b].append((a, c))
Q, K = map(int, input().split())

# K からの距離を求める
dist = [-1] * (N + 1)
dist[K] = 0
stack = [K]
while stack:
    v = stack.pop()
    for u, c in graph[v]:
        if dist[u] == -1:
            dist[u] = dist[v] + c
            stack.append(u)

for _ in range(Q):
    x, y = map(int, input().split())
    print(dist[x] + dist[y])
```

計算量：O(N + Q)

## 間違えやすいところ

- 質問のたびに探索すると、10^5 × 10^5 で間に合いません。

## 覚えておきたいこと

「必ず K を通る」なら、**K を始点に1回だけ**探索する。
