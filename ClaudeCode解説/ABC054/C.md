# ABC054 C - One-stroke Path

[問題ページ](https://atcoder.jp/contests/abc054/tasks/abc054_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：順列の全探索**

## 問題の要約

N 個の頂点のグラフで、頂点 1 から始めて、全部の頂点を1回ずつ通る道は何通りありますか。

- N ≤ 8

## 考え方

頂点 1 は最初と決まっているので、残りの頂点を回る順番を全部試します。順番は最大で 7! = **5040通り**しかありません。

`itertools.permutations` で全部の順番を作り、隣り合う頂点の間に**全部辺があるか**を確認します。

## 小さい例で確認

入力
```text
3 3
1 2
1 3
2 3
```

出力
```text
2
```

1→2→3 と 1→3→2 の2通りです。

## コード

```python
from itertools import permutations

N, M = map(int, input().split())
connected = [[False] * (N + 1) for _ in range(N + 1)]
for _ in range(M):
    a, b = map(int, input().split())
    connected[a][b] = connected[b][a] = True

count = 0
for order in permutations(range(2, N + 1)):
    route = (1,) + order
    if all(connected[p][q] for p, q in zip(route, route[1:])):
        count += 1
print(count)
```

計算量：O(N! )（N = 8 で約 5040 × 7 回）

## 間違えやすいところ

- 辺は両方向に通れるので、`connected` に両方向を入れます。

## 覚えておきたいこと

「全部を1回ずつ」で N が 8〜9 以下なら、**順列を全部試す**。
