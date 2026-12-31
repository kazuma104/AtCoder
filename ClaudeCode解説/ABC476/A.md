# ABC476 A - Appender

[問題ページ](https://atcoder.jp/contests/abc476/tasks/abc476_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：e で終わるなら r だけ**

## 問題の要約

文字列 S が `e` で終わるなら `r` を、違えば `er` を最後につけて出力してください。

## 考え方

最後の文字を `endswith` で調べます。

## 小さい例で確認

入力
```text
write
```

出力
```text
writer
```

e で終わるので r だけです。

## コード

```python
S = input()
print(S + ("r" if S.endswith("e") else "er"))
```

計算量：O(1)

## 間違えやすいところ

- かっこがないと、足す順番が変わってしまいます。

## 覚えておきたいこと

条件で変わる部分は、**かっこでくくる**。
