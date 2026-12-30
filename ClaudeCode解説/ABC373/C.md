# ABC373 C - Max Ai+Bj

[問題ページ](https://atcoder.jp/contests/abc373/tasks/abc373_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：それぞれの最大を足す**

## 問題の要約

数列 A, B から1つずつ選んで、`A_i + B_j` を最大にしてください。

- N ≤ 5×10^5

## 考え方

i と j は別々に選べます。だから、A の最大と B の最大を足せばよいです。

## 小さい例で確認

入力
```text
2
-1 5
3 -7
```

出力
```text
8
```

5 + 3 = 8 です。

## コード

```python
input()
A = list(map(int, input().split()))
B = list(map(int, input().split()))
print(max(A) + max(B))
```

計算量：O(N)

## 間違えやすいところ

- i と j は、同じ番号でなくてもかまいません。

## 覚えておきたいこと

別々に選べるものは、**別々に最大にする**。
