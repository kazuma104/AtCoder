# ABC291 A - camel Case

[問題ページ](https://atcoder.jp/contests/abc291/tasks/abc291_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大文字の場所**

## 問題の要約

文字列 S に、大文字がちょうど 1 つあります。何文字目か求めてください。

## 考え方

先頭から見て、`isupper()` が True になる場所を探します。

## 小さい例で確認

入力
```text
aBc
```

出力
```text
2
```

B は 2 文字目です。

## コード

```python
S = input()
for i, c in enumerate(S, 1):
    if c.isupper():
        print(i)
```

計算量：O(|S|)

## 間違えやすいところ

- 1 から数えます。`enumerate(S, 1)` で 1 から番号がつきます。

## 覚えておきたいこと

大文字の判定は `isupper()`。
