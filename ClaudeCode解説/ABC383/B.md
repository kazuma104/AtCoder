# ABC383 B - Humidifier 2

[問題ページ](https://atcoder.jp/contests/abc383/tasks/abc383_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2つの場所を全部試す**

## 問題の要約

H×W のマス目に、床 `.` と机 `#` があります。違う 2 つの床に加湿器を置き、どちらかから距離（縦の差 + 横の差）が D 以下の床が加湿されます。加湿される床の個数の最大を求めてください。

- H, W ≤ 10

## 考え方

床は多くても 100 個なので、2 つの選び方は約 5000 通りです。それぞれで全部の床を調べても、50 万回です。

## 小さい例で確認

入力
```text
2 3 1
.#.
.#.
```

出力
```text
4
```

左の列と右の列に 1 つずつ置きます。

## コード

```python
from itertools import combinations

H, W, D = map(int, input().split())
S = [input() for _ in range(H)]
F = [(i, j) for i in range(H) for j in range(W) if S[i][j] == "."]
best = 0
for (a, b), (c, d) in combinations(F, 2):
    n = sum(abs(x - a) + abs(y - b) <= D or abs(x - c) + abs(y - d) <= D for x, y in F)
    best = max(best, n)
print(best)
```

計算量：O((HW)³)

## 間違えやすいところ

- 机のマスは数えません。

## 覚えておきたいこと

小さいマス目なら、**2 つの場所の組を全部試せる**。
