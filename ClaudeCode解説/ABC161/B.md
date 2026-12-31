# ABC161 B - Popular Vote

[問題ページ](https://atcoder.jp/contests/abc161/tasks/abc161_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：割り算を掛け算に直す**

## 問題の要約

N 個の商品の得票数があります。得票数が、総投票数の `1/(4M)` 以上の商品を M 個以上選べるなら `Yes`、選べないなら `No` を出力してください。

## 考え方

条件 `A_i ≥ 合計 ÷ (4M)` を、両辺に 4M を掛けて `A_i × 4M ≥ 合計` とします。整数だけの計算になります。

これに合う商品の個数が、M 以上かを調べます。

## 小さい例で確認

入力
```text
4 1
5 4 2 1
```

出力
```text
Yes
```

合計 12 の 4 分の 1 は 3 で、5 と 4 が選べます。

## コード

```python
N, M = map(int, input().split())
A = list(map(int, input().split()))
s = sum(A)
print("Yes" if sum(a * 4 * M >= s for a in A) >= M else "No")
```

計算量：O(N)

## 間違えやすいところ

- 切り捨ての割り算を使うと、境目で間違えます。

## 覚えておきたいこと

分数の条件は、**掛け算に直す**。
