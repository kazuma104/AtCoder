# ABC204 C - Tour

[問題ページ](https://atcoder.jp/contests/abc204/tasks/abc204_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部の町から探索**

## 問題の要約

一方通行の道のあるグラフで、「スタートからゴールに行ける」という町の組は何通りありますか（同じ町も含む）。

- N, M ≤ 2000

## 考え方

それぞれの町から探索（幅優先探索など）を行い、行ける町の数を足します。

1回の探索は O(N + M) なので、N 回行っても `2000 × 4000` = 800万回で間に合います。

## 小さい例で確認

入力
```text
3 2
1 2
2 3
```

出力
```text
6
```

1 から3個、2 から2個、3 から1個です。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N)]
for _ in range(M):
    a, b = map(int, input().split())
    graph[a - 1].append(b - 1)

ans = 0
for start in range(N):
    seen = {start}
    queue = [start]
    for v in queue:
        for to in graph[v]:
            if to not in seen:
                seen.add(to)
                queue.append(to)
    ans += len(queue)
print(ans)
```

計算量：O(N(N + M))

## 間違えやすいところ

- 道を1本も使わない（スタートとゴールが同じ）場合も数えます。

## 覚えておきたいこと

N が 2000 くらいなら、**全部の頂点から探索**できる。
