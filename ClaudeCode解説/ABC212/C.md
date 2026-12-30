# ABC212 C - Min Difference

[問題ページ](https://atcoder.jp/contests/abc212/tasks/abc212_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：並べ替えて近い相手を探す**

## 問題の要約

数列 A と B から1つずつ選び、差の絶対値の最小値を求めてください。

- N, M ≤ 2×10^5

## 考え方

A の数 a について、B の中で一番近い数は、「a 以上の最小の数」か「a より小さい最大の数」のどちらかです。

B を小さい順に並べておけば、**二分探索**でこの2つがすぐに見つかります。これを全部の a について行います。

## 小さい例で確認

入力
```text
2 2
1 6
4 9
```

出力
```text
2
```

6 と 4 の差が 2 です。

## コード

```python
from bisect import bisect_left

N, M = map(int, input().split())
A = list(map(int, input().split()))
B = sorted(map(int, input().split()))
best = 10**9
for a in A:
    i = bisect_left(B, a)
    if i < M:
        best = min(best, B[i] - a)
    if i > 0:
        best = min(best, a - B[i - 1])
print(best)
```

計算量：O((N + M) log M)

## 間違えやすいところ

- 端では、片方の相手しかいないことがあります。

## 覚えておきたいこと

「一番近い数」は、**並べ替えて二分探索**し、両隣を調べる。
