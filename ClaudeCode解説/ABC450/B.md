# ABC450 B - Split Ticketing

[問題ページ](https://atcoder.jp/contests/abc450/tasks/abc450_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3つの駅を全部試す**

## 問題の要約

N 個の駅の、駅 i から j へのコスト C_{i,j}（i < j）があります。`a < b < c` で、直接行くより b で乗りかえた方が安いものがあるなら `Yes`、ないなら `No` を出力してください。

- N ≤ 100

## 考え方

3 つの駅の選び方は約 16 万通りなので、全部調べます。

i 行目には、j = i + 1 からのコストが並んでいるので、`C[i][j − i − 1]` で取り出します。

## 小さい例で確認

入力
```text
3
5 10
3
```

出力
```text
Yes
```

5 + 3 = 8 は 10 より小さいです。

## コード

```python
from itertools import combinations

N = int(input())
C = [list(map(int, input().split())) for _ in range(N - 1)]


def cost(i, j):
    return C[i][j - i - 1]


ok = any(cost(a, b) + cost(b, c) < cost(a, c) for a, b, c in combinations(range(N), 3))
print("Yes" if ok else "No")
```

計算量：O(N³)

## 間違えやすいところ

- 入力は右上の半分だけなので、列の番号がずれています。

## 覚えておきたいこと

番号のずれは、**関数にまとめて**間違いを減らす。
