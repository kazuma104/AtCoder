# ABC304 Ex - Constrained Topological Sort

[問題ページ](https://atcoder.jp/contests/abc304/tasks/abc304_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：矢印に合わせて、締め切りを縮めておく**

## 問題の要約

N 頂点の有向グラフに、1〜N の番号 P を1つずつ付けます。矢印 s → t では `P_s < P_t`、また `L_i ≤ P_i ≤ R_i` を満たすものがあるか判定し、あれば1つ答えてください。

- N ≤ 2×10^5、M ≤ 4×10^5

## 考え方

### 範囲を縮める

s → t の矢印があれば、

- `P_t ≥ P_s + 1` なので、`L_t` は `L_s + 1` 以上
- `P_s ≤ P_t − 1` なので、`R_s` は `R_t − 1` 以下

としてよいです。トポロジカル順に L を、逆順に R を縮めます。輪があれば、答えは No です。

### 矢印を忘れる

縮めた後は、矢印を忘れて、「範囲の中に番号を1つずつ付ける」問題にします。番号 1, 2, …, N の順に、「L が今の番号以下で、まだ付けていない頂点」の中から、**R が一番小さいもの**を選びます（締め切りの近いものから）。R をこえていたら No です。

s → t なら、`L_s < L_t` かつ `R_s < R_t` なので、t が候補にあるとき、s はもう付け終わっているか、s の方が先に選ばれます。だから、矢印の条件も自然に満たされます。

## 小さい例で確認

入力
```text
3 2
1 2
3 2
2 3
1 3
1 1
```

出力
```text
Yes
2 3 1
```

頂点3が 1、頂点1が 2、頂点2が 3 です。

## コード

```python
import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    graph = [[] for _ in range(N + 1)]
    indegree = [0] * (N + 1)
    for i in range(2, 2 + 2 * M, 2):
        s, t = data[i], data[i + 1]
        graph[s].append(t)
        indegree[t] += 1
    pos = 2 + 2 * M
    L = [0] + data[pos::2]
    R = [0] + data[pos + 1::2]
    order = [v for v in range(1, N + 1) if indegree[v] == 0]
    for v in order:
        for u in graph[v]:
            if L[u] < L[v] + 1:
                L[u] = L[v] + 1
            indegree[u] -= 1
            if indegree[u] == 0:
                order.append(u)
    if len(order) < N:
        print("No")
        return
    for v in reversed(order):
        for u in graph[v]:
            if R[v] > R[u] - 1:
                R[v] = R[u] - 1
    waiting = [[] for _ in range(N + 1)]
    for v in range(1, N + 1):
        if L[v] > N:
            print("No")
            return
        waiting[L[v]].append(v)
    P = [0] * (N + 1)
    heap = []
    for i in range(1, N + 1):
        for v in waiting[i]:
            heappush(heap, (R[v], v))
        if not heap:
            print("No")
            return
        r, v = heappop(heap)
        if r < i:
            print("No")
            return
        P[v] = i
    print("Yes")
    print(*P[1:])


main()
```

計算量：O((N + M) + N log N)

## 間違えやすいところ

- L と R の縮め方の向きが逆です。L は矢印の順、R は逆順です。

## 覚えておきたいこと

順番の条件は、**範囲の方に先に反映**させると、締め切り順の欲張り法だけで解ける。
