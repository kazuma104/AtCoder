# ABC360 A - A Healthy Breakfast

[問題ページ](https://atcoder.jp/contests/abc360/tasks/abc360_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：左にあるか**

## 問題の要約

`R`, `M`, `S` が 1 つずつの文字列で、R が M より左にあれば `Yes`、なければ `No` を出力してください。

## 考え方

場所を `find` で調べてくらべます。

## 小さい例で確認

入力
```text
RSM
```

出力
```text
Yes
```

R は 1 文字目、M は 3 文字目です。

## コード

```python
S = input()
print("Yes" if S.find("R") < S.find("M") else "No")
```

計算量：O(1)

## 間違えやすいところ

- となり同士である必要はありません。

## 覚えておきたいこと

前後の関係は**場所をくらべる**。
