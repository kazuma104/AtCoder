# ABC224 E - Integers on Grid

[問題ページ](https://atcoder.jp/contests/abc224/tasks/abc224_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大きい数から決める**

## 問題の要約

マス目の N 個のマスに正の整数があります。コマを、同じ行か同じ列の、より大きい数のマスへ動かします。それぞれのマスから始めて、最大で何回動かせますか。

- H, W, N ≤ 2×10^5

## 考え方

大きい数のマスへしか動けないので、**大きい数から順に**答えを決めていきます。

マス (r, c) の答えは、「同じ行か列にある、もっと大きいマスの答えの最大 + 1」です。

行ごと、列ごとに、「今までに決まった答えの最大 + 1」を1つずつ持っておけば、すぐに計算できます。

```
答え = max(row[r], col[c])
row[r] = max(row[r], 答え + 1)（列も同じ）
```

ただし、**同じ数のマス**同士は動けません。同じ数のマスは、先に全部の答えを計算してから、まとめて row と col を更新します。

## 小さい例で確認

入力
```text
2 2 3
1 1 1
1 2 2
2 2 3
```

出力
```text
2
1
0
```

1 → 2 → 3 と動けます。

## コード

```python
import sys
from itertools import groupby
input = sys.stdin.readline

H, W, N = map(int, input().split())
cells = []
for i in range(N):
    r, c, a = map(int, input().split())
    cells.append((-a, r, c, i))
cells.sort()

row = [0] * (H + 1)
col = [0] * (W + 1)
ans = [0] * N
for _, group in groupby(cells, key=lambda x: x[0]):
    group = list(group)  # 同じ数のマス
    for _, r, c, i in group:
        ans[i] = max(row[r], col[c])
    for _, r, c, i in group:
        row[r] = max(row[r], ans[i] + 1)
        col[c] = max(col[c], ans[i] + 1)
print("\n".join(map(str, ans)))
```

計算量：O(N log N)

## 間違えやすいところ

- 1つずつ更新すると、同じ数のマスへ動けることになってしまいます。

## 覚えておきたいこと

「大きい方へだけ動ける」なら、**大きい順に答えを決める** DP。
