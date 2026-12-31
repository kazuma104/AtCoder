# ABC015 A - 高橋くんの研修

[問題ページ](https://atcoder.jp/contests/abc015/tasks/abc015_1) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：長さをくらべる**

## 問題の要約

長さの違う 2 つの文字列 A, B のうち、長い方を出力してください。

## 考え方

文字列の長さは `len()` で分かります。

`max(A, B, key=len)` と書くと、「長さでくらべたときに一番大きいもの」が得られます。if でくらべても同じです。

## 小さい例で確認

入力
```text
isuruu
isleapyear
```

出力
```text
isleapyear
```

6 文字と 10 文字です。

## コード

```python
A = input()
B = input()
print(max(A, B, key=len))
```

計算量：O(文字数)

## 間違えやすいところ

- `max(A, B)` だけだと、長さではなく辞書順でくらべてしまいます。

## 覚えておきたいこと

`key=` で、くらべる基準を決められる。
