# ABC360 D - Ghost Ants

[問題ページ](https://atcoder.jp/contests/abc360/tasks/abc360_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：右向きのアリごとに、出会う左向きのアリを数える**

## 問題の要約

数直線上の N 匹のアリが、右か左へ、速さ 1 で進みます。時刻 T + 0.1 までに、すれちがう組は何組ですか。

- N ≤ 2×10^5、座標は全部違う整数

## 考え方

すれちがうのは、**左にいて右へ進むアリ**と、**右にいて左へ進むアリ**だけです。

位置が x と y（x < y）のとき、間の距離は1秒に2ずつ縮まります。だから、時刻 T + 0.1 までにすれちがう条件は、

```
y − x ≤ 2T + 0.2
```

で、整数なので `y − x ≤ 2T` です。

左向きのアリの位置を小さい順に並べておき、右向きのアリ x ごとに、`x < y ≤ x + 2T` の y の個数を**二分探索**で数えます。

## 小さい例で確認

入力
```text
6 3
101010
-5 -1 0 1 2 4
```

出力
```text
5
```

右向きは −5, 0, 2、左向きは −1, 1, 4 で、2 + 2 + 1 = 5 です。

## コード

```python
from bisect import bisect_right

N, T = map(int, input().split())
S = input()
X = list(map(int, input().split()))
left = sorted(x for x, s in zip(X, S) if s == "0")
ans = 0
for x, s in zip(X, S):
    if s == "1":
        ans += bisect_right(left, x + 2 * T) - bisect_right(left, x)
print(ans)
```

計算量：O(N log N)

## 間違えやすいところ

- ちょうど時刻 T に出会う場合も数えます。0.1 はそのためのものです。

## 覚えておきたいこと

向かい合って進むものは、**距離が2倍の速さで縮まる**。範囲の個数は二分探索。
