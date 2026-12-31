# ABC357 B - Uppercase and Lowercase

[問題ページ](https://atcoder.jp/contests/abc357/tasks/abc357_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：多い方にそろえる**

## 問題の要約

英字の文字列（長さは奇数）で、大文字が小文字より多ければ全部大文字に、そうでなければ全部小文字に変えて出力してください。

## 考え方

大文字の個数を数え、半分より多いかを調べます。

## 小さい例で確認

入力
```text
AtCoder
```

出力
```text
atcoder
```

大文字 2、小文字 5 です。

## コード

```python
S = input()
up = sum(c.isupper() for c in S)
print(S.upper() if up * 2 > len(S) else S.lower())
```

計算量：O(|S|)

## 間違えやすいところ

- 長さが奇数なので、同じ個数にはなりません。

## 覚えておきたいこと

全体の変換は `upper()` と `lower()`。
