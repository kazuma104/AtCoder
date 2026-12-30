# ABC140 C - Maximal Value

[問題ページ](https://atcoder.jp/contests/abc140/tasks/abc140_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：両方の条件の小さい方**

## 問題の要約

B_i ≥ max(A_i, A_{i+1}) が全部の i で成り立ちます。B が分かっているとき、A の合計の最大値を求めてください。

## 考え方

A_i に関係する条件は、`A_i ≤ B_{i−1}` と `A_i ≤ B_i` の2つです。だから、A_i の最大は**2つの小さい方**です。

- 両端の A_1 は B_1、A_N は B_{N−1}
- 間の A_i は `min(B_{i−1}, B_i)`

全部を同時に最大にできるので、足せば答えです。

## 小さい例で確認

入力
```text
3
2 5
```

出力
```text
9
```

A は 2, 2, 5 で合計 9 です。

## コード

```python
N = int(input())
B = list(map(int, input().split()))
total = B[0] + B[-1]
for i in range(N - 2):
    total += min(B[i], B[i + 1])
print(total)
```

計算量：O(N)

## 間違えやすいところ

- 両端は条件が1つしかありません。

## 覚えておきたいこと

「max 以上」の条件は、**1つずつの条件に分ける**。
