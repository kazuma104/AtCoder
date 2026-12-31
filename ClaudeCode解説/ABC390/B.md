# ABC390 B - Geometric Sequence

[問題ページ](https://atcoder.jp/contests/abc390/tasks/abc390_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：割り算を掛け算に直す**

## 問題の要約

長さ N の正の整数の列が、等比数列（となりとの比がいつも同じ）なら `Yes`、違えば `No` を出力してください。

- A_i ≤ 10^9

## 考え方

比の条件 `A[i + 1] ÷ A[i] = A[1] ÷ A[0]` を、掛け算に直します。

```
A[i + 1] × A[0] = A[i] × A[1]
```

整数だけで正確に調べられます。

## 小さい例で確認

入力
```text
5
3 6 12 24 48
```

出力
```text
Yes
```

2 倍ずつです。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
print("Yes" if all(A[i + 1] * A[0] == A[i] * A[1] for i in range(N - 1)) else "No")
```

計算量：O(N)

## 間違えやすいところ

- 小数の割り算では、少しだけ違う比を同じと見なすことがあります。

## 覚えておきたいこと

比が等しいかは、**たすき掛け**で調べる。
