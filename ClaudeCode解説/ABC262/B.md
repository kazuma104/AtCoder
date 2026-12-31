# ABC262 B - Triangle (Easier)

[問題ページ](https://atcoder.jp/contests/abc262/tasks/abc262_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3つの頂点を全部試す**

## 問題の要約

N 頂点 M 辺のグラフから、3 つの頂点がおたがいに全部つながっている組（三角形）の個数を求めてください。

- N ≤ 100

## 考え方

3 つの選び方は約 16 万通りなので、全部試します。「i と j がつながっているか」をすぐ調べられるように、`N×N` の表を作っておきます。

## 小さい例で確認

入力
```text
5 6
1 5
4 5
2 3
1 4
3 5
2 5
```

出力
```text
2
```

(1,4,5) と (2,3,5) です。

## コード

```python
from itertools import combinations

N, M = map(int, input().split())
g = [[False] * N for _ in range(N)]
for _ in range(M):
    u, v = map(int, input().split())
    g[u - 1][v - 1] = g[v - 1][u - 1] = True
print(sum(g[a][b] and g[b][c] and g[a][c] for a, b, c in combinations(range(N), 3)))
```

計算量：O(N³)

## 間違えやすいところ

- 表は、両方の向きに印をつけます。

## 覚えておきたいこと

つながりをすぐ調べる表を**隣接行列**という。
