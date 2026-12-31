# ABC131 A - Security

[問題ページ](https://atcoder.jp/contests/abc131/tasks/abc131_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：となり同士をくらべる**

## 問題の要約

4 桁の数字列に、同じ数字が続く場所があるなら `Bad`、なければ `Good` を出力してください。

## 考え方

となり合う 3 組をくらべます。1 つでも同じなら `Bad` です。

## 小さい例で確認

入力
```text
3776
```

出力
```text
Bad
```

7 が続いています。

## コード

```python
S = input()
print("Bad" if any(S[i] == S[i + 1] for i in range(3)) else "Good")
```

計算量：O(1)

## 間違えやすいところ

- 離れた場所の同じ数字は、かまいません。

## 覚えておきたいこと

4 文字のとなり同士は **3 組**。
