# ABC475 C - Walk the Line

[問題ページ](https://atcoder.jp/contests/abc475/tasks/abc475_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：左右のどちらかを往復、もう片方は行ったきり**

## 問題の要約

N 個の街が一直線に並び、隣同士は長さ A_i の道で結ばれています。街 S から始めて、合計 L 以下の距離を動くとき、訪れる街の個数の最大を求めてください。

- N ≤ 8000

## 考え方

訪れた街は、S を含む**続いた範囲**になります。左のはしまでの距離を a、右のはしまでの距離を b とすると、短い動き方は次のどちらかです。

- 先に左へ行ってもどり、右へ行く：`2a + b`
- 先に右へ行ってもどり、左へ行く：`a + 2b`

左のはしを1つ決めます（a が決まる）。使える b は、`L − 2a` 以下か、`(L − a) ÷ 2` 以下、つまり、この2つの大きい方以下です。右のはしは**二分探索**で求まります。

## 小さい例で確認

入力
```text
4 2 7
3 2 4
```

出力
```text
3
```

左へ 3、もどって右へ 2 だと 8 ですが、右へ 2、もどって左へ 3 なら 7 です。

## コード

```python
from bisect import bisect_right
from itertools import accumulate

N, S, L = map(int, input().split())
X = [0] + list(accumulate(map(int, input().split())))
S -= 1
ans = 0
for l in range(S + 1):
    a = X[S] - X[l]
    if a > L:
        continue
    b = max(L - 2 * a, (L - a) // 2)
    r = bisect_right(X, X[S] + b) - 1
    ans = max(ans, r - l + 1)
print(ans)
```

計算量：O(N log N)

## 間違えやすいところ

- 往復する方が短い側とは限らないので、両方の動き方を考えます。

## 覚えておきたいこと

左右に広がる動きは、**片方だけが往復**。はしを1つ決めて、もう片方を探す。
