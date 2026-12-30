# ABC243 E - Edge Deletion

[問題ページ](https://atcoder.jp/contests/abc243/tasks/abc243_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：寄り道しても同じ長さなら消せる**

## 問題の要約

つながったグラフから、「どの2頂点の最短距離も変わらない」ように辺を消します。最大で何本消せますか。

- N ≤ 300

## 考え方

辺 (a, b)（長さ c）を消せるのは、a から b へ、**別の頂点 k を通って c 以下**で行けるときです。

```
D[a][k] + D[k][b] ≤ c
```

長さは全部 1 以上なので、k を通る道の辺は、どれも c より短いです。だから、長い辺から順に「短い辺でできた道」に置きかえていけるので、条件を満たす辺は**全部同時に消せます**。

全部の2頂点の最短距離 D は、**ワーシャル・フロイド法**で求めます。numpy を使うと速くなります。

## 小さい例で確認

入力
```text
3 3
1 2 2
2 3 3
1 3 6
```

出力
```text
1
```

1-3 は、2 を通れば 5 で行けるので消せます。

## コード

```python
import sys
import numpy as np
input = sys.stdin.readline

N, M = map(int, input().split())
INF = 10**15
D = np.full((N, N), INF)
edges = []
for _ in range(M):
    a, b, c = map(int, input().split())
    D[a - 1, b - 1] = D[b - 1, a - 1] = c
    edges.append((a - 1, b - 1, c))
for k in range(N):
    D = np.minimum(D, D[:, k, None] + D[k])
np.fill_diagonal(D, INF)  # a や b 自身を通る場合を除く

print(sum(int((D[a] + D[b]).min() <= c) for a, b, c in edges))
```

計算量：O(N³)

## 間違えやすいところ

- k = a や k = b だと、`D[a][a] + D[a][b]` が必ず c 以下になってしまいます。

## 覚えておきたいこと

「なくても最短距離が変わらない辺」は、**別の頂点を通って同じ長さ以下で行ける**辺。
