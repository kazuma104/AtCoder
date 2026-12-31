# ABC296 C - Gap Existence

[問題ページ](https://atcoder.jp/contests/abc296/tasks/abc296_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：引き算の相手を集合から探す**

## 問題の要約

数列 A の中に、`A_i − A_j = X` となる組があるか判定してください（i = j でもよい）。

- N ≤ 2×10^5

## 考え方

全部の組を試すと `N²` で間に合いません。

A_j を1つ決めると、必要な A_i は `A_j + X` に決まります。だから、A を**集合（set）**にしておき、それぞれの a について `a + X` があるかを調べればよいです。

## 小さい例で確認

入力
```text
4 5
3 1 4 6
```

出力
```text
Yes
```

6 − 1 = 5 です。

## コード

```python
N, X = map(int, input().split())
A = set(map(int, input().split()))
print("Yes" if any(a + X in A for a in A) else "No")
```

計算量：O(N)

## 間違えやすいところ

- X = 0 のときは、i = j で必ず Yes です。

## 覚えておきたいこと

2つの組を探す問題は、**1つを決めて、相手を集合から探す**。
