# ABC468 A - Maximal Value

[問題ページ](https://atcoder.jp/contests/abc468/tasks/abc468_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：両どなりより大きい**

## 問題の要約

列の中で、`A_i < A_{i+1} > A_{i+2}` となる i の個数を求めてください。

## 考え方

続いた 3 つを順に見ます。Python では `a < b > c` とそのまま書けます。

## 小さい例で確認

入力
```text
5
1 3 2 5 4
```

出力
```text
2
```

3 と 5 が山になっています。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
print(sum(A[i] < A[i + 1] > A[i + 2] for i in range(N - 2)))
```

計算量：O(N)

## 間違えやすいところ

- 両はしの数は、となりが片方しかないので数えません。

## 覚えておきたいこと

3 つ続きを見るときは `range(N − 2)`。
