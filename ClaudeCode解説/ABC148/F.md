# ABC148 F - Playing Tag on Tree

[問題ページ](https://atcoder.jp/contests/abc148/tasks/abc148_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：逃げ切れる一番遠い場所**

## 問題の要約

木の上で鬼ごっこをします。高橋君（u から）が先に動いて逃げ、青木君（v から）が追いかけます。お互いに最善を尽くすとき、青木君が動く回数を求めてください。

- N ≤ 10^5

## 考え方

高橋君は、「**青木君より先に着ける場所**」のうち、青木君から**一番遠い場所**へ逃げるのが最善です。

u からの距離を `du`、v からの距離を `dv` とします。`du[x] < dv[x]` を満たす x の中で、`dv[x]` の最大を求めます。

その場所（木の端）に着いた高橋君は、青木君が隣に来るまで待つように動きます。最後は、青木君が隣に来たところで高橋君が動かされ、すぐ捕まります。青木君が動く回数は `dv[x] − 1` です。

## 小さい例で確認

入力
```text
4 2 1
1 2
2 3
3 4
```

出力
```text
2
```

頂点4は u から 2、v から 3。3 − 1 = 2 回です。

## コード

```python
import sys
input = sys.stdin.readline

N, u, v = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)


def distances(start):
    dist = [-1] * (N + 1)
    dist[start] = 0
    stack = [start]
    while stack:
        x = stack.pop()
        for y in graph[x]:
            if dist[y] == -1:
                dist[y] = dist[x] + 1
                stack.append(y)
    return dist


du = distances(u)
dv = distances(v)
print(max(dv[x] for x in range(1, N + 1) if du[x] < dv[x]) - 1)
```

計算量：O(N)

## 間違えやすいところ

- 答えは距離そのものではなく、1 を引いたものです。

## 覚えておきたいこと

追いかけっこは、**両方からの距離**をくらべる。
