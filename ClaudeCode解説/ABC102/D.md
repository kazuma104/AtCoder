# ABC102 D - Equal Cut

[問題ページ](https://atcoder.jp/contests/abc102/tasks/arc100_b) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：真ん中を固定 + しゃくとり**

## 問題の要約

数列を3か所で切って、4つの部分に分けます。4つの合計の、最大と最小の差をできるだけ小さくしてください。

- N ≤ 2×10^5

## 考え方

### 真ん中の切れ目を固定する

3か所を全部試すと多すぎます。**真ん中の切れ目**を決めると、左半分と右半分は別々に考えられます。それぞれ、**できるだけ半分に近く**分けるのが最善です。

### 切れ目は右にしか動かない

真ん中の切れ目を右に動かすと、左半分は長くなるので、左の切れ目も右に動きます（戻ることはない）。右の切れ目も同じです。だから、しゃくとり法で、全体で O(N) で調べられます。

次に進めた方が、2つの差が小さくなる（か同じ）なら進めます。

合計は累積和ですぐに求められます。

## 小さい例で確認

入力
```text
5
3 2 4 1 2
```

出力
```text
2
```

[3], [2], [4], [1, 2] と切ると、合計は 3, 2, 4, 3 で、差は 2 です。

## コード

```python
from itertools import accumulate

N = int(input())
A = list(map(int, input().split()))
total = [0] + list(accumulate(A))


def gap(l, m, r):
    # 区間 [l, m) と [m, r) の合計の差
    return abs((total[m] - total[l]) - (total[r] - total[m]))


best = float("inf")
i, k = 1, 3
for j in range(2, N - 1):  # 真ん中の切れ目
    while i + 1 < j and gap(0, i + 1, j) <= gap(0, i, j):
        i += 1
    k = max(k, j + 1)
    while k + 1 < N and gap(j, k + 1, N) <= gap(j, k, N):
        k += 1
    parts = (total[i], total[j] - total[i], total[k] - total[j], total[N] - total[k])
    best = min(best, max(parts) - min(parts))
print(best)
```

計算量：O(N)

## 間違えやすいところ

- 4つの部分は、どれも空ではいけません。切れ目の範囲に注意します。

## 覚えておきたいこと

切れ目が3つなら、**真ん中を固定**して左右を別々に。
