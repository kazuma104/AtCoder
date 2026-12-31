# ABC475 A - mnclr

[問題ページ](https://atcoder.jp/contests/abc475/tasks/abc475_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：間に o をはさむ**

## 問題の要約

文字列の、となり合う文字の間に `o` を入れて出力してください。

## 考え方

`"o".join(文字列)` は、文字の間に `o` をはさんでつなげます。

## 小さい例で確認

入力
```text
mnclr
```

出力
```text
monocolor
```

4 か所に入ります。

## コード

```python
print("o".join(input()))
```

計算量：O(1)

## 間違えやすいところ

- 前や後ろには入れません。

## 覚えておきたいこと

間にはさむのは `join`。
