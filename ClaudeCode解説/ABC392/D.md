# ABC392 D - Doubles

[問題ページ](https://atcoder.jp/contests/abc392/tasks/abc392_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：目ごとの確率の積を足す**

## 問題の要約

N 個のサイコロがあり、i 番目は K_i 個の面を持ちます（同じ数の面があってもよい）。2個を選んで振るとき、同じ目が出る確率の最大を求めてください。

- N ≤ 100、面の合計 ≤ 10^5、目 ≤ 10^5

## 考え方

サイコロ i で目 x が出る確率を `p_i(x)` とします（x の面の数 ÷ K_i）。サイコロ i, j で同じ目が出る確率は、

```
Σ_x p_i(x) × p_j(x)
```

です。

組は `100 × 99 ÷ 2` = 4950 通りです。サイコロごとに、`{目: 確率}` の辞書を作っておき、種類の少ない方の目だけを調べれば、全部で `100 × 10^5` = 1000万回以下です。

## 小さい例で確認

入力
```text
3
3 1 2 3
4 1 2 2 1
6 1 2 3 4 5 6
```

出力
```text
0.3333333333333333
```

1番目と2番目で、1/3 × 1/2 × 2 = 1/3 です。

## コード

```python
from collections import Counter

N = int(input())
dice = []
for _ in range(N):
    K, *A = map(int, input().split())
    dice.append({x: c / K for x, c in Counter(A).items()})
dice.sort(key=len)
best = 0
for j in range(N):
    q = dice[j]
    for i in range(j):  # i の方が、目の種類が少ない
        total = 0
        for x, p in dice[i].items():
            if x in q:
                total += p * q[x]
        best = max(best, total)
print(best)
```

計算量：O(N × 面の合計)

## 間違えやすいところ

- 同じ目の面が2つ以上あることもあります。

## 覚えておきたいこと

同じ目が出る確率は、**目ごとの確率の積の合計**。
