# ABC170 B - Crane and Turtle

[問題ページ](https://atcoder.jp/contests/abc170/tasks/abc170_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：個数を全部試す**

## 問題の要約

足が 2 本の鶴と、4 本の亀が、合わせて X 匹、足は合計 Y 本です。このような組み合わせがあるなら `Yes`、ないなら `No` を出力してください。

## 考え方

鶴の数を 0 から X まで全部試します。亀は残りの数なので、足の合計が Y になるかを調べます。

## 小さい例で確認

入力
```text
3 8
```

出力
```text
Yes
```

鶴 2 匹と亀 1 匹です。

## コード

```python
X, Y = map(int, input().split())
print("Yes" if any(2 * a + 4 * (X - a) == Y for a in range(X + 1)) else "No")
```

計算量：O(X)

## 間違えやすいところ

- どちらかが 0 匹でもかまいません。

## 覚えておきたいこと

1 つを決めれば**もう 1 つも決まる**。
