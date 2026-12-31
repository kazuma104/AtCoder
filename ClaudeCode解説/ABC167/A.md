# ABC167 A - Registration

[問題ページ](https://atcoder.jp/contests/abc167/tasks/abc167_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最後の1文字を除いてくらべる**

## 問題の要約

文字列 T が、文字列 S の後ろに 1 文字足したものなら `Yes`、違うなら `No` を出力してください。

## 考え方

T の最後の 1 文字を除いた `T[:-1]` が、S と同じかを調べます。

## 小さい例で確認

入力
```text
chokudai
chokudaiz
```

出力
```text
Yes
```

z を足したものです。

## コード

```python
S = input()
T = input()
print("Yes" if T[:-1] == S else "No")
```

計算量：O(1)

## 間違えやすいところ

- `S in T` だと、前に 1 文字足したものも `Yes` になってしまいます。

## 覚えておきたいこと

最後の 1 文字を除くのは `[:-1]`。
