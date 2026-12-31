# ABC093 A - abc of ABC

[問題ページ](https://atcoder.jp/contests/abc093/tasks/abc093_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：並べ替えてくらべる**

## 問題の要約

a, b, c だけの 3 文字の文字列 S が、`abc` の並べ替えなら `Yes`、違えば `No` を出力してください。

## 考え方

S の種類が 3 つあれば、a, b, c が 1 つずつです。`len(set(S)) == 3` を調べます。

## 小さい例で確認

入力
```text
bac
```

出力
```text
Yes
```

a, b, c が 1 つずつです。

## コード

```python
S = input()
print("Yes" if len(set(S)) == 3 else "No")
```

計算量：O(1)

## 間違えやすいところ

- `aab` のように、同じ文字がある場合は `No` です。

## 覚えておきたいこと

並べ替えかどうかは、**文字の個数だけ**を見る。
