# ABC395 A - Strictly Increasing?

[問題ページ](https://atcoder.jp/contests/abc395/tasks/abc395_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：となりより大きいか**

## 問題の要約

列 A が、`A_1 < A_2 < … < A_N` を満たすなら `Yes`、違えば `No` を出力してください。

## 考え方

となり同士を全部くらべます。

## 小さい例で確認

入力
```text
3
1 2 5
```

出力
```text
Yes
```

ずっと増えています。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
print("Yes" if all(A[i] < A[i + 1] for i in range(N - 1)) else "No")
```

計算量：O(N)

## 間違えやすいところ

- 同じ値が続くときは `No` です。`A == sorted(A)` だけでは、同じ値を見落とします。

## 覚えておきたいこと

ずっと増える（同じはだめ）ことを**狭義単調増加**という。
