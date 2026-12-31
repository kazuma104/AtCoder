# ABC146 D - Coloring Edges on Tree

[問題ページ](https://atcoder.jp/contests/abc146/tasks/abc146_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：木の辺の塗り分け**

## 問題の要約

木の辺に色を塗り、同じ頂点から出る辺が全部違う色になるようにします。使う色の数が最小の塗り方を1つ答えてください。

- N ≤ 10^5

## 考え方

辺が一番多く集まる頂点では、その本数だけ色が必要です。だから、最小の色の数は `次数（つながる辺の数）の最大` 以上です。

実は、ちょうどその数で塗れます。根から順にたどり、頂点 v に来たら、「親から来た辺の色」**以外**の色を 1, 2, 3, ... と順に子への辺に塗ります。必要な色の番号は、v の次数を超えません。

## 小さい例で確認

入力
```text
4
1 2
2 3
2 4
```

出力
```text
3
1
2
3
```

頂点2に3本集まるので3色です。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
for i in range(N - 1):
    a, b = map(int, input().split())
    graph[a].append((b, i))
    graph[b].append((a, i))

color = [0] * (N - 1)
stack = [(1, 0, 0)]  # (頂点, 親, 親から来た辺の色)
while stack:
    v, parent, used = stack.pop()
    c = 0
    for u, i in graph[v]:
        if u == parent:
            continue
        c += 1
        if c == used:  # 親から来た辺の色は飛ばす
            c += 1
        color[i] = c
        stack.append((u, v, c))

print(max(len(g) for g in graph))
print("\n".join(map(str, color)))
```

計算量：O(N)

## 間違えやすいところ

- 色は「入力された辺の順番」で出力します。

## 覚えておきたいこと

木は**根から順に、親と違うもの**を選べば決められる。
