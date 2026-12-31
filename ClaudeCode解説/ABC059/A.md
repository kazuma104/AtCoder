# ABC059 A - Three-letter acronym

[問題ページ](https://atcoder.jp/contests/abc059/tasks/abc059_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：先頭の文字を集める**

## 問題の要約

3 つの単語の先頭の文字をつなげ、大文字にして出力してください。

## 考え方

単語ごとに `w[0]` で先頭の文字を取り出してつなげ、`upper()` で大文字にします。

## 小さい例で確認

入力
```text
at coder beginner
```

出力
```text
ACB
```

a, c, b を大文字にします。

## コード

```python
print("".join(w[0] for w in input().split()).upper())
```

計算量：O(1)

## 間違えやすいところ

- 大文字にするのを忘れないようにします。

## 覚えておきたいこと

文字列の集まりは `"".join(…)` でつなげる。
