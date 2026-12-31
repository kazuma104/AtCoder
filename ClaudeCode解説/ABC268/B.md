# ABC268 B - Prefix?

[問題ページ](https://atcoder.jp/contests/abc268/tasks/abc268_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：先頭が一致するか**

## 問題の要約

文字列 S が、T の先頭の部分と同じなら `Yes`、違えば `No` を出力してください。

## 考え方

`T.startswith(S)` で調べられます。S の方が長いときは、自然に False になります。

## 小さい例で確認

入力
```text
atco
atcoder
```

出力
```text
Yes
```

先頭の 4 文字が同じです。

## コード

```python
S = input()
T = input()
print("Yes" if T.startswith(S) else "No")
```

計算量：O(1)

## 間違えやすいところ

- `S in T` だと、途中にある場合も当てはまってしまいます。

## 覚えておきたいこと

先頭の一致は `startswith`、後ろの一致は `endswith`。
