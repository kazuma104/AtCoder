# ABC146 B - ROT N

[問題ページ](https://atcoder.jp/contests/abc146/tasks/abc146_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：26 で割った余り**

## 問題の要約

英大文字の文字列 S の各文字を、アルファベット順で N 個後の文字に変えて出力してください（Z の次は A）。

## 考え方

文字を 0〜25 の番号に直し、N を足して、26 で割った余りにします。それを文字にもどします。

文字と番号の対応は、`"ABC…Z"` の文字列を使うと分かりやすいです。

## 小さい例で確認

入力
```text
2
ABCXYZ
```

出力
```text
CDEZAB
```

Y は A に、Z は B に変わります。

## コード

```python
N = int(input())
S = input()
L = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
print("".join(L[(L.index(c) + N) % 26] for c in S))
```

計算量：O(26 × |S|)

## 間違えやすいところ

- 余りを取らないと、Z をこえたときにエラーになります。

## 覚えておきたいこと

文字をずらす計算は、**番号に直す → 足す → 余り → 文字にもどす**。
