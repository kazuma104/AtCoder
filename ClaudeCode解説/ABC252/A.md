# ABC252 A - ASCII code

[問題ページ](https://atcoder.jp/contests/abc252/tasks/abc252_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：番号から文字へ**

## 問題の要約

文字コード N（97〜122）の英小文字を出力してください。

## 考え方

`chr(N)` で文字に直せます。

## 小さい例で確認

入力
```text
97
```

出力
```text
a
```

97 は a です。

## コード

```python
print(chr(int(input())))
```

計算量：O(1)

## 間違えやすいところ

- 逆に、文字から番号へは `ord` です。

## 覚えておきたいこと

番号 → 文字は `chr`。
