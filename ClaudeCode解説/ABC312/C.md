# ABC312 C - Invisible Hand

[問題ページ](https://atcoder.jp/contests/abc312/tasks/abc312_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：変わる値段だけを試す**

## 問題の要約

売り手 i は A_i 円以上なら売り、買い手 j は B_j 円以下なら買います。「売りたい人の数 ≥ 買いたい人の数」となる最小の値段 X を求めてください。

- N, M ≤ 2×10^5

## 考え方

X を大きくすると、売りたい人は増え、買いたい人は減ります。だから、条件を満たすかどうかは、ある値段を境に変わります。**二分探索**で境目を探します。

- 売りたい人の数：`A_i ≤ X` の個数
- 買いたい人の数：`B_j ≥ X` の個数

毎回全員を数えても、`(N + M) × 30` = 1200万回です。並べ替えて二分探索で数えれば、もっと速くなります。

X = 0 では、売りたい人は0人なので条件を満たしません（買い手がいるから）。`10^9 + 1` 円なら、買いたい人が0人なので必ず満たします。

## 小さい例で確認

入力
```text
3 4
110 90 120
100 80 120 10000
```

出力
```text
110
```

110 円で、売り手が2人、買い手が2人です。

## コード

```python
from bisect import bisect_left, bisect_right

N, M = map(int, input().split())
A = sorted(map(int, input().split()))
B = sorted(map(int, input().split()))
low, high = 0, 10**9 + 1
while high - low > 1:
    X = (low + high) // 2
    if bisect_right(A, X) >= M - bisect_left(B, X):
        high = X
    else:
        low = X
print(high)
```

計算量：O(N log N + M log M)

## 間違えやすいところ

- 答えが `10^9 + 1` になることもあります。

## 覚えておきたいこと

片方が増えて片方が減るなら、**二分探索**で境目を見つける。
