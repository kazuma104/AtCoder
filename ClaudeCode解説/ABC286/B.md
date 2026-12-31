# ABC286 B - Cat

[問題ページ](https://atcoder.jp/contests/abc286/tasks/abc286_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：文字列の置きかえ**

## 問題の要約

文字列 S の中の `na` を、全部 `nya` に変えて出力してください。

## 考え方

`replace("na", "nya")` で、全部置きかえられます。変えた後に新しく `na` ができることはありません。

## 小さい例で確認

入力
```text
4
naan
```

出力
```text
nyaan
```

先頭の na が変わります。

## コード

```python
N = int(input())
print(input().replace("na", "nya"))
```

計算量：O(N)

## 間違えやすいところ

- `n` だけ、`a` だけは変えません。

## 覚えておきたいこと

置きかえは `replace`。
