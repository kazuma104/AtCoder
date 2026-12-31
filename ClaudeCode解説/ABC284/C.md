# ABC284 C - Count Connected Components

[問題ページ](https://atcoder.jp/contests/abc284/tasks/abc284_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：つながりの個数を数える**

## 問題の要約

N 頂点 M 辺のグラフの、連結成分（つながっているかたまり）の個数を求めてください。

- N ≤ 100

## 考え方

まだ見ていない頂点から探索を始めて、行ける頂点に全部印を付けます。これで1つの連結成分を調べ終わります。

だから、「**探索を始めた回数**」が連結成分の個数です。

## 小さい例で確認

入力
```text
4 2
1 2
3 2
```

出力
```text
2
```

{1, 2, 3} と {4} です。

## コード

```python
N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)
seen = [False] * (N + 1)
ans = 0
for s in range(1, N + 1):
    if seen[s]:
        continue
    ans += 1
    seen[s] = True
    stack = [s]
    while stack:
        v = stack.pop()
        for u in graph[v]:
            if not seen[u]:
                seen[u] = True
                stack.append(u)
print(ans)
```

計算量：O(N + M)

## 間違えやすいところ

- 辺が1本もない頂点も、1つの連結成分です。

## 覚えておきたいこと

連結成分の個数は、**探索を始めた回数**。
