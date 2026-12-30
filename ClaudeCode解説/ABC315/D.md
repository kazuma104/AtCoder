# ABC315 D - Magical Cookies

[問題ページ](https://atcoder.jp/contests/abc315/tasks/abc315_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行と列ごとに、色の個数だけを数える**

## 問題の要約

H×W のクッキーがあります。「2枚以上残っていて、全部同じ色の行と列」に同時に印を付けて取り除くことを、できなくなるまで繰り返します。残る枚数を求めてください。

- H, W ≤ 2000

## 考え方

1枚ずつ消していくと、何度も全体を見ることになります。代わりに、**行ごと・列ごとの、色の個数**だけを持ちます。

- 行の中で一番多い色の個数が、残っている列の数と同じ（で、2以上）なら、その行は全部同じ色
- 色 c の行を1つ消すと、残っている全部の列で、色 c の個数が1減る

列についても同じです。

1回の繰り返しで、行か列が少なくとも1つ消えるので、繰り返しは `H + W` 回以下です。1回の計算は、numpy で `(H + W) × 26` です。

最後の答えは、`残っている行の数 × 残っている列の数` です。

## 小さい例で確認

入力
```text
4 3
aaa
aaa
abc
abd
```

出力
```text
2
```

1・2行目と1列目が消え、次に残りの b の列が消えて、c と d が残ります。

## コード

```python
import sys
import numpy as np

H, W = map(int, input().split())
grid = np.array([list(sys.stdin.readline().strip().encode()) for _ in range(H)]) - ord("a")
row = np.zeros((H, 26), dtype=np.int64)  # 行ごとの色の個数
col = np.zeros((W, 26), dtype=np.int64)
for c in range(26):
    same = grid == c
    row[:, c] = same.sum(axis=1)
    col[:, c] = same.sum(axis=0)
row_alive = np.ones(H, dtype=bool)
col_alive = np.ones(W, dtype=bool)
h, w = H, W
while True:
    r = np.flatnonzero(row_alive & (row.max(axis=1) == w)) if w >= 2 else []
    c = np.flatnonzero(col_alive & (col.max(axis=1) == h)) if h >= 2 else []
    if len(r) == 0 and len(c) == 0:
        break
    row_colors = row[r].argmax(axis=1) if len(r) else []
    col_colors = col[c].argmax(axis=1) if len(c) else []
    for x in row_colors:
        col[:, x] -= 1
    for x in col_colors:
        row[:, x] -= 1
    row_alive[r] = False
    col_alive[c] = False
    h -= len(r)
    w -= len(c)
print(h * w)
```

計算量：O((H + W)² × 26)

## 間違えやすいところ

- 行と列は**同時に**調べます。行を消した後の状態で列を調べてはいけません。

## 覚えておきたいこと

「全部同じ色か」は、**色ごとの個数**だけで分かる。
