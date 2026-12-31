# ABC400 B - Sum of Geometric Series

[問題ページ](https://atcoder.jp/contests/abc400/tasks/abc400_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大きくなったら止める**

## 問題の要約

`X = 1 + N + N² + … + N^M` を求めてください。10^9 をこえるなら `inf` を出力します。

- N ≤ 10^9、M ≤ 100

## 考え方

Python なら、大きい整数もそのまま計算できます。ほかの言語では、こえたところで計算をやめないと、桁があふれてしまいます。

## 小さい例で確認

入力
```text
7 3
```

出力
```text
400
```

1 + 7 + 49 + 343 です。

## コード

```python
N, M = map(int, input().split())
X = sum(N ** i for i in range(M + 1))
print(X if X <= 10 ** 9 else "inf")
```

計算量：O(M)

## 間違えやすいところ

- i は 0 から M までなので、項は M + 1 個です。

## 覚えておきたいこと

大きくなる計算は、**こえたらすぐ止める**と安全。
