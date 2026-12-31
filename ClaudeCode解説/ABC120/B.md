# ABC120 B - K-th Common Divisor

[問題ページ](https://atcoder.jp/contests/abc120/tasks/abc120_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大きい方から数える**

## 問題の要約

A も B も割り切る正の整数のうち、K 番目に大きいものを求めてください。

- A, B ≤ 100

## 考え方

100 以下なので、大きい方から順に全部調べます。両方を割り切るものを集めると、K 番目がそのまま答えです。

## 小さい例で確認

入力
```text
8 12 2
```

出力
```text
2
```

共通の約数は 4, 2, 1 です。

## コード

```python
A, B, K = map(int, input().split())
divs = [d for d in range(min(A, B), 0, -1) if A % d == 0 and B % d == 0]
print(divs[K - 1])
```

計算量：O(min(A, B))

## 間違えやすいところ

- K 番目は、0 から数えると `[K - 1]` です。

## 覚えておきたいこと

`range(大きい方, 0, -1)` で、大きい方から順にくり返せる。
