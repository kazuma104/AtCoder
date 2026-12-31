# ABC180 B - Various distances

[問題ページ](https://atcoder.jp/contests/abc180/tasks/abc180_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3つの距離**

## 問題の要約

N 個の数 x_i について、「絶対値の合計」「2 乗の合計の平方根」「絶対値の最大」を 1 行ずつ出力してください。

- N ≤ 10^5

## 考え方

先に全部を絶対値にしておくと、3 つとも簡単に計算できます。平方根は `math.sqrt` です。

## 小さい例で確認

入力
```text
2
2 -1
```

出力
```text
3
2.236067977499790
2
```

2 + 1、√5、2 です。

## コード

```python
from math import sqrt

N = int(input())
x = [abs(int(v)) for v in input().split()]
print(sum(x))
print(sqrt(sum(v * v for v in x)))
print(max(x))
```

計算量：O(N)

## 間違えやすいところ

- 3 つ目は、もとの値の最大ではなく、絶対値の最大です。

## 覚えておきたいこと

同じ準備（絶対値）は、**先に 1 回**だけする。
