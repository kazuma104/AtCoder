# ABC168 D - .. (Double Dots)

[問題ページ](https://atcoder.jp/contests/abc168/tasks/abc168_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：BFSで来た方向を記録**

## 問題の要約

部屋 1 以外の全部の部屋に、隣の部屋を1つ指す道しるべを置きます。たどると最短で部屋 1 に着くようにしてください。

- N ≤ 10^5、M ≤ 2×10^5

## 考え方

部屋 1 から BFS（幅優先探索）をします。初めて部屋 u に来たとき、直前の部屋 v は、部屋 1 に1歩近い部屋です。だから、**道しるべは v** を指せばよいのです。

どの部屋にも行けることが約束されているので、答えは必ず `Yes` です。

## 小さい例で確認

入力
```text
4 4
1 2
2 3
3 4
4 2
```

出力
```text
Yes
1
2
2
```

3 も 4 も、2 を通るのが最短です。

## コード

```python
import sys
from collections import deque
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

sign = [0] * (N + 1)  # 道しるべ
sign[1] = 1
queue = deque([1])
while queue:
    v = queue.popleft()
    for u in graph[v]:
        if sign[u] == 0:
            sign[u] = v
            queue.append(u)
print("Yes")
print("\n".join(map(str, sign[2:])))
```

計算量：O(N + M)

## 間違えやすいところ

- 深さ優先探索では、最短とは限りません。

## 覚えておきたいこと

BFS で「**どこから来たか**」を記録すると、最短の道が分かる。
