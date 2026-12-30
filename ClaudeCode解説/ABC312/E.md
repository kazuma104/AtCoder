# ABC312 E - Tangency of Cuboids

[問題ページ](https://atcoder.jp/contests/abc312/tasks/abc312_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：小さいマスに番号を書いて、隣をくらべる**

## 問題の要約

重ならない N 個の直方体（座標は 0〜100）があります。それぞれについて、面で接しているほかの直方体の個数を求めてください。

- N ≤ 10^5

## 考え方

座標が100以下なので、空間は `100³` = 100万個の小さい立方体に分けられます。

1. それぞれの小さい立方体に、**自分を含む直方体の番号**を書く（なければ 0）。直方体は重ならないので、書く回数は全部で100万回以下
2. 隣り合う小さい立方体の番号をくらべる。違う番号なら、その2つの直方体は面で接している

隣の組は、x, y, z の3方向で約300万組です。同じ組が何度も出てくるので、重なりを除いてから、直方体ごとに数えます。

numpy を使うと、配列を1つずらしたもの同士をくらべるだけで済みます。

## 小さい例で確認

入力
```text
4
0 0 0 1 1 1
0 0 1 1 1 2
1 1 1 2 2 2
3 3 3 4 4 4
```

出力
```text
1
1
0
0
```

1番目と2番目が接しています。2番目と3番目は辺だけで、面では接していません。

## コード

```python
import sys
import numpy as np

data = list(map(int, sys.stdin.buffer.read().split()))
N = data[0]
G = np.zeros((100, 100, 100), dtype=np.int64)
for i in range(N):
    a, b, c, d, e, f = data[1 + 6 * i:7 + 6 * i]
    G[a:d, b:e, c:f] = i + 1
pairs = []
for p, q in ((G[1:], G[:-1]), (G[:, 1:], G[:, :-1]), (G[:, :, 1:], G[:, :, :-1])):
    p, q = p.ravel(), q.ravel()
    ok = (p != q) & (p > 0) & (q > 0)
    p, q = p[ok], q[ok]
    pairs.append(np.minimum(p, q) * (N + 1) + np.maximum(p, q))
pairs = np.unique(np.concatenate(pairs))
count = np.bincount(pairs // (N + 1), minlength=N + 1)
count += np.bincount(pairs % (N + 1), minlength=N + 1)
print("\n".join(map(str, count[1:].tolist())))
```

計算量：O(100³ log)

## 間違えやすいところ

- 辺や点だけで触れているものは、数えません。

## 覚えておきたいこと

座標が小さい図形の問題は、**小さいマスに分けて番号を書く**。
