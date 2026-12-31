# ABC278 E - Grid Filling

[問題ページ](https://atcoder.jp/contests/abc278/tasks/abc278_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：数字ごとの一番外側の長方形**

## 問題の要約

H×W のマスに 1〜N の数が書かれています。h×w の長方形で隠す場所を全部試し、隠れていないマスにある数の種類を、それぞれ答えてください。

- H, W, N ≤ 300

## 考え方

ある数 v が完全に見えなくなるのは、**v が書かれたマスが全部**、隠す長方形に入っているときです。

それは、「v のマスを全部囲む一番小さい長方形」が、隠す長方形に入っていることと同じです。

v のマスの、行の最小・最大を `r1, r2`、列の最小・最大を `c1, c2` とします。隠す長方形の左上を (k, l) とすると（0 から数える）、条件は、

```
r2 − h + 1 ≤ k ≤ r1
c2 − w + 1 ≤ l ≤ c1
```

です。だから、この範囲の (k, l) に「v が消える」と1を足せばよいです。

答えは、`全部の種類の数 − 消える種類の数` です。

## 小さい例で確認

入力
```text
2 3 3 1 2
1 1 2
3 2 2
```

出力
```text
2 3
2 3
```

左上の 1 1 を隠すと 1 が消え、左下の 3 2 を隠すと 3 が消えます。右下の 2 2 を隠しても、上に 2 が残ります。

## コード

```python
import numpy as np

H, W, N, h, w = map(int, input().split())
A = np.array([list(map(int, input().split())) for _ in range(H)])
hidden = np.zeros((H - h + 1, W - w + 1), dtype=int)
kinds = 0
for v in range(1, N + 1):
    rows, cols = np.nonzero(A == v)
    if len(rows) == 0:
        continue
    kinds += 1
    top = max(0, rows.max() - h + 1)
    left = max(0, cols.max() - w + 1)
    hidden[top:rows.min() + 1, left:cols.min() + 1] += 1
for row in kinds - hidden:
    print(*row)
```

計算量：O(HWN)（numpy でまとめて計算）

## 間違えやすいところ

- 範囲の始まりがマイナスにならないように、0 と大きい方をとります。

## 覚えておきたいこと

「全部が長方形に入る」は、**一番外側の4つの端**だけで判定できる。
