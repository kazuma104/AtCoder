# ABC126 D - Even Relation

[問題ページ](https://atcoder.jp/contests/abc126/tasks/abc126_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：根からの距離の偶奇**

## 問題の要約

重みつきの木があります。頂点を2色で塗り、同じ色の頂点同士の距離が必ず偶数になるようにしてください。

- N ≤ 10^5

## 考え方

頂点1からの距離を `d[v]` とします。2つの頂点 u, v の距離は、共通の部分（w まで）を2回引いて、

```
d[u] + d[v] − 2 × d[w]
```

です。`2 × d[w]` は偶数なので、**d[u] と d[v] の偶奇が同じなら、距離は偶数**です。

だから、頂点1からの距離が偶数なら白、奇数なら黒に塗ればよいのです。

## 小さい例で確認

入力
```text
3
1 2 1
2 3 1
```

出力
```text
0
1
0
```

頂点1からの距離は 0, 1, 2 です。1 と 3 が同じ色で、距離は 2 です。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    u, v, w = map(int, input().split())
    graph[u].append((v, w))
    graph[v].append((u, w))

color = [-1] * (N + 1)
color[1] = 0
stack = [1]
while stack:
    v = stack.pop()
    for u, w in graph[v]:
        if color[u] == -1:
            color[u] = (color[v] + w) % 2
            stack.append(u)
print("\n".join(map(str, color[1:])))
```

計算量：O(N)

## 間違えやすいところ

- 白と黒が全部逆の答えも正解です。

## 覚えておきたいこと

木の距離の**偶奇**は、根からの距離の偶奇だけで分かる。
