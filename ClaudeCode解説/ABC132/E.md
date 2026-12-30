# ABC132 E - Hopscotch Addict

[問題ページ](https://atcoder.jp/contests/abc132/tasks/abc132_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：状態を増やしたBFS**

## 問題の要約

一方通行のグラフで、1回の「けんけんぱ」ではちょうど3回移動します。S から T に、最小で何回のけんけんぱで行けますか。行けなければ −1 です。

- N, M ≤ 10^5

## 考え方

頂点だけでなく、「**けんけんぱの途中のどこか**（0, 1, 2）」も一緒に覚えます。

```
状態 = (頂点, 移動した回数を3で割った余り)
```

状態は全部で 3N 個です。辺 v → u をたどると、`(v, r)` から `(u, (r+1) % 3)` へ移ります。

BFS で (S, 0) から (T, 0) までの最短の移動回数を求め、3で割れば答えです。

## 小さい例で確認

入力
```text
4 4
1 2
2 3
3 4
4 1
1 4
```

出力
```text
1
```

1→2→3→4 で、ちょうど1回です。

## コード

```python
import sys
from collections import deque
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v = map(int, input().split())
    graph[u].append(v)
S, T = map(int, input().split())

dist = [[-1] * 3 for _ in range(N + 1)]
dist[S][0] = 0
queue = deque([(S, 0)])
while queue:
    v, r = queue.popleft()
    nr = (r + 1) % 3
    for u in graph[v]:
        if dist[u][nr] == -1:
            dist[u][nr] = dist[v][r] + 1
            queue.append((u, nr))

print(dist[T][0] // 3 if dist[T][0] != -1 else -1)
```

計算量：O(N + M)

## 間違えやすいところ

- 途中で T を通っても、着いたことにはなりません。余り 0 で T にいるときだけです。

## 覚えておきたいこと

「ちょうど何回ごと」の条件があるときは、**余りを状態に加える**。
