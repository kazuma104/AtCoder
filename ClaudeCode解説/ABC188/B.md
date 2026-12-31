# ABC188 B - Orthogonality

[問題ページ](https://atcoder.jp/contests/abc188/tasks/abc188_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：掛けて足す**

## 問題の要約

長さ N の列 A, B について、`A_1B_1 + A_2B_2 + … + A_NB_N` が 0 なら `Yes`、違えば `No` を出力してください。

- N ≤ 10^5

## 考え方

`zip` で同じ場所の組を取り出し、掛けて足します。

## 小さい例で確認

入力
```text
2
-3 6
4 2
```

出力
```text
Yes
```

−12 + 12 = 0 です。

## コード

```python
N = int(input())
A = map(int, input().split())
B = map(int, input().split())
print("Yes" if sum(a * b for a, b in zip(A, B)) == 0 else "No")
```

計算量：O(N)

## 間違えやすいところ

- 1 つ 1 つの積が 0 である必要はありません。合計が 0 かどうかです。

## 覚えておきたいこと

この合計を**内積**という。
