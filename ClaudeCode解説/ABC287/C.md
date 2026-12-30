# ABC287 C - Path Graph?

[問題ページ](https://atcoder.jp/contests/abc287/tasks/abc287_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一本道の条件**

## 問題の要約

N 頂点 M 辺のグラフが、全部の頂点が1列に並んだ「一本道」の形かどうかを判定してください。

- N, M ≤ 2×10^5

## 考え方

一本道のグラフには、次の3つの特徴があります。

1. 辺の数が `N − 1`
2. どの頂点の辺も **2本以下**
3. 全部の頂点が**つながっている**

逆に、この3つを満たせば、必ず一本道です（つながっていて辺が N − 1 本なら木で、枝分かれがないから）。

つながっているかは、頂点1から探索して、N 個全部に行けるかで確かめます。

## 小さい例で確認

入力
```text
4 3
1 3
4 2
3 2
```

出力
```text
Yes
```

1 − 3 − 2 − 4 と並びます。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)
seen = [False] * (N + 1)
seen[1] = True
queue = [1]
for v in queue:
    for u in graph[v]:
        if not seen[u]:
            seen[u] = True
            queue.append(u)
ok = M == N - 1 and len(queue) == N and all(len(g) <= 2 for g in graph)
print("Yes" if ok else "No")
```

計算量：O(N + M)

## 間違えやすいところ

- 辺が2本以下でも、輪と一本道に分かれている場合があります。つながりも確かめます。

## 覚えておきたいこと

グラフの形の判定は、**辺の数・頂点ごとの本数・つながり**の3つを見る。
