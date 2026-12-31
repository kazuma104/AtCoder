# ABC365 C - Transportation Expenses

[問題ページ](https://atcoder.jp/contests/abc365/tasks/abc365_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：上限を決めれば合計が分かるので、二分探索**

## 問題の要約

N 人の交通費 A_i を、1人 `min(x, A_i)` 円まで補助します。合計が M 円以下になる x の最大を求めてください。いくらでも大きくできるなら `infinite` と答えてください。

- N ≤ 2×10^5

## 考え方

x を大きくすると、合計は増える（または変わらない）だけです。だから、「合計が M 以下になる最大の x」を**二分探索**で求めます。

`Σ A_i ≤ M` なら、いくら大きくてもよいので `infinite` です。そうでなければ、x は A の最大より小さいです。

1回の判定は O(N) で、30 回くらい行います。A を並べ、先頭からの合計を作っておけば、1回の判定が O(log N) になり、もっと速くなります。

## 小さい例で確認

入力
```text
4 8
1 3 2 4
```

出力
```text
2
```

1 + 2 + 2 + 2 = 7 です。x = 3 なら 9 になります。

## コード

```python
from bisect import bisect_right
from itertools import accumulate

N, M = map(int, input().split())
A = sorted(map(int, input().split()))
prefix = [0] + list(accumulate(A))


def total(x):
    k = bisect_right(A, x)  # x 以下の人数
    return prefix[k] + (N - k) * x


if prefix[N] <= M:
    print("infinite")
else:
    ok, ng = 0, A[-1]
    while ng - ok > 1:
        x = (ok + ng) // 2
        if total(x) <= M:
            ok = x
        else:
            ng = x
    print(ok)
```

計算量：O(N log N)

## 間違えやすいところ

- 答えは 0 になることもあります。

## 覚えておきたいこと

「大きくすると合計も増える」ときの限界は、**二分探索**。
