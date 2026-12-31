# ABC199 A - Square Inequality

[問題ページ](https://atcoder.jp/contests/abc199/tasks/abc199_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：式をそのまま調べる**

## 問題の要約

`A² + B² < C²` なら `Yes`、そうでなければ `No` を出力してください。

## 考え方

式の通りに書いて調べます。

## 小さい例で確認

入力
```text
2 2 4
```

出力
```text
Yes
```

8 < 16 です。

## コード

```python
A, B, C = map(int, input().split())
print("Yes" if A * A + B * B < C * C else "No")
```

計算量：O(1)

## 間違えやすいところ

- 等しいときは `No` です。

## 覚えておきたいこと

2 乗は `A * A` か `A ** 2`。
