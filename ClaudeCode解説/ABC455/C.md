# ABC455 C - Vanish

[問題ページ](https://atcoder.jp/contests/abc455/tasks/abc455_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：同じ値をまとめて、合計の大きい順に消す**

## 問題の要約

数列 A に、「整数 x を選び、値が x の要素を全部 0 にする」操作を、ちょうど K 回行います。最後の合計の最小を求めてください。

- N ≤ 3×10^5

## 考え方

値が x の要素が c 個あるとき、x を選ぶと、合計が `x × c` だけ減ります。値ごとに別々なので、**`x × c` が大きい順に K 個**選べばよいです。

値の種類が K より少ないときは、残りの操作で、何も起こらない x を選べばよいので、問題ありません。

## 小さい例で確認

入力
```text
5 1
3 1 1 1 2
```

出力
```text
5
```

3 → 3、1 → 3、2 → 2 が減る量です。3 だけ減らして 8 − 3 = 5 です。

## コード

```python
from collections import Counter

N, K = map(int, input().split())
A = list(map(int, input().split()))
gain = sorted((x * c for x, c in Counter(A).items()), reverse=True)
print(sum(A) - sum(gain[:K]))
```

計算量：O(N log N)

## 間違えやすいところ

- 大きい値から選ぶのではなく、「値 × 個数」の大きい順です。

## 覚えておきたいこと

まとめて消えるものは、**まとめたときの合計**でくらべる。
