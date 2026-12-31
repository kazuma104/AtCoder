# ABC321 D - Set Menu

[問題ページ](https://atcoder.jp/contests/abc321/tasks/abc321_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：合計が P 以下の相手だけ、そのまま足す**

## 問題の要約

主菜 N 個（価格 A_i）と副菜 M 個（価格 B_j）の全部の組について、`min(A_i + B_j, P)` の合計を求めてください。

- N, M ≤ 2×10^5

## 考え方

主菜 a を1つ決めます。`a + b ≤ P`、つまり `b ≤ P − a` となる副菜はそのままの和、それ以外は P 円です。

B を小さい順に並べておけば、「P − a 以下」の副菜は、前から k 個です。k は**二分探索**で求まります。

- 前の k 個：`a × k + （前の k 個の B の合計）`
- 残り：`P × (M − k)`

B の合計は、累積和で O(1) で分かります。

## 小さい例で確認

入力
```text
2 2 7
3 5
6 1
```

出力
```text
24
```

min(9,7) + 4 + min(11,7) + 6 = 24 です。

## コード

```python
from bisect import bisect_right
from itertools import accumulate

N, M, P = map(int, input().split())
A = list(map(int, input().split()))
B = sorted(map(int, input().split()))
total = [0] + list(accumulate(B))
ans = 0
for a in A:
    k = bisect_right(B, P - a)
    ans += a * k + total[k] + P * (M - k)
print(ans)
```

計算量：O((N + M) log M)

## 間違えやすいところ

- 全部の組を計算すると、400億回になります。

## 覚えておきたいこと

`min` の合計は、**どちらが選ばれるかの境目**を二分探索で見つける。
