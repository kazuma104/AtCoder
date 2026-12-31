# ABC279 B - LOOKUP

[問題ページ](https://atcoder.jp/contests/abc279/tasks/abc279_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：部分文字列か**

## 問題の要約

文字列 T が、S の中に続いて出てくるなら `Yes`、出てこないなら `No` を出力してください。

## 考え方

Python では `T in S` で調べられます。

## 小さい例で確認

入力
```text
voltage
tag
```

出力
```text
Yes
```

vol**tag**e に含まれます。

## コード

```python
S = input()
T = input()
print("Yes" if T in S else "No")
```

計算量：O(|S| × |T|)

## 間違えやすいところ

- とびとびに文字がそろっているだけでは `No` です。

## 覚えておきたいこと

部分文字列の判定は `in`。
