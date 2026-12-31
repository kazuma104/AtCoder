# ABC267 E - Erasing Vertices 2

[問題ページ](https://atcoder.jp/contests/abc267/tasks/abc267_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：今、一番安いものから消す**

## 問題の要約

グラフの頂点を1つずつ全部消します。頂点を消す費用は、まだ残っている隣の頂点の数 A の合計です。「費用の最大値」が最小になるようにするとき、その値を求めてください。

- N, M ≤ 2×10^5

## 考え方

頂点を消すと、ほかの頂点の費用は**減るだけ**で、増えることはありません。だから、「今、一番安い頂点」を消すのが一番良いです（**貪欲法**）。

理由：答えが X 以下にできるなら、今の費用が X 以下の頂点はいつ消してもよく、早く消してもほかが安くなるだけで、損はないからです。

「一番安い頂点」は、**ヒープ**で取り出します。消すたびに隣の費用が減るので、新しい費用でもう一度入れます。古いものが出てきたら捨てます（ダイクストラ法と同じやり方）。

## 小さい例で確認

入力
```text
4 3
3 1 4 1
1 2
2 3
3 4
```

出力
```text
2
```

頂点1（費用1）、頂点3（費用2）の順に消すと、残りは費用 0 です。

## コード

```python
import sys
from heapq import heapify, heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    A = data[2:2 + N]
    graph = [[] for _ in range(N)]
    cost = [0] * N
    for i in range(2 + N, 2 + N + 2 * M, 2):
        u, v = data[i] - 1, data[i + 1] - 1
        graph[u].append(v)
        graph[v].append(u)
        cost[u] += A[v]
        cost[v] += A[u]
    heap = [(cost[v], v) for v in range(N)]
    heapify(heap)
    done = [False] * N
    ans = 0
    while heap:
        c, v = heappop(heap)
        if done[v] or c != cost[v]:
            continue
        done[v] = True
        ans = max(ans, c)
        for to in graph[v]:
            if not done[to]:
                cost[to] -= A[v]
                heappush(heap, (cost[to], to))
    print(ans)


main()
```

計算量：O((N + M) log M)

## 間違えやすいところ

- 答えは合計ではなく、1回ごとの費用の**最大値**です。

## 覚えておきたいこと

消すとほかが安くなるだけなら、**今一番安いものから消す**貪欲法。
