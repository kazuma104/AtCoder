# ABC255 E - Lucky Numbers

[問題ページ](https://atcoder.jp/contests/abc255/tasks/abc255_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最初の数を決めると全部決まる**

## 問題の要約

`A_i + A_{i+1} = S_i` が全部成り立つ数列 A を1つ選びます。A の中の「ラッキーナンバー」（M 個の数 X_j）の個数の最大値を求めてください。

- N ≤ 10^5、M ≤ 10

## 考え方

A_1 を決めると、`A_2 = S_1 − A_1`、`A_3 = S_2 − A_2`、… と全部決まります。

A_1 = 0 としたときの数列を B とすると、A_1 = t のときは、

- 奇数番目：`A_i = B_i + t`
- 偶数番目：`A_i = B_i − t`

A_i がラッキーナンバー X_j になるような t は、1つに決まります。

- 奇数番目：`t = X_j − B_i`
- 偶数番目：`t = B_i − X_j`

全部の (i, j)（最大100万通り）について、この t を数え、**一番多く出てきた回数**が答えです。

## 小さい例で確認

入力
```text
3 2
3 5
1 2
```

出力
```text
2
```

A = 1, 2, 3 で 1 と 2 がラッキーナンバーです。

## コード

```python
from collections import Counter

N, M = map(int, input().split())
S = list(map(int, input().split()))
X = list(map(int, input().split()))
votes = []
b = 0
for i in range(N):
    if i > 0:
        b = S[i - 1] - b
    if i % 2 == 0:
        votes += [x - b for x in X]
    else:
        votes += [b - x for x in X]
print(max(Counter(votes).values()))
```

計算量：O(NM)

## 間違えやすいところ

- X_j は全部違うので、同じ i が同じ t に2回入ることはありません。

## 覚えておきたいこと

1つ決めると全部決まるなら、「**どの値にすれば当たるか**」の票を集めて、一番多いものを選ぶ。
