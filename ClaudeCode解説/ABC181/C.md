# ABC181 C - Collinearity

[問題ページ](https://atcoder.jp/contests/abc181/tasks/abc181_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3点を全部試す**

## 問題の要約

平面上の N 個の点の中に、同じ直線上にある3点があるか判定してください。

- N ≤ 100

## 考え方

3点の選び方は約16万通りなので、全部試します。

3点 A, B, C が一直線上にあるのは、「A から B への向き」と「A から C への向き」が平行なときです。向きを (x1, y1), (x2, y2) とすると、`x1 × y2 = x2 × y1` で判定できます。

割り算で傾きを求めるより、掛け算の方が、誤差も 0 で割る心配もありません。

## 小さい例で確認

入力
```text
3
0 0
1 1
2 2
```

出力
```text
Yes
```

(1,1) と (2,2) の向きは平行です。

## コード

```python
from itertools import combinations

N = int(input())
P = [tuple(map(int, input().split())) for _ in range(N)]
answer = "No"
for (ax, ay), (bx, by), (cx, cy) in combinations(P, 3):
    if (bx - ax) * (cy - ay) == (cx - ax) * (by - ay):
        answer = "Yes"
        break
print(answer)
```

計算量：O(N³)

## 間違えやすいところ

- 縦の直線では傾きが計算できません（0 で割ることになる）。

## 覚えておきたいこと

平行の判定は、**掛け算の比較**で行う。
