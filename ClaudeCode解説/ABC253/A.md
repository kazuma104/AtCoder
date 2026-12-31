# ABC253 A - Median?

[問題ページ](https://atcoder.jp/contests/abc253/tasks/abc253_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：真ん中か**

## 問題の要約

b が、a, b, c の中央値（小さい順に並べた真ん中）なら `Yes`、違えば `No` を出力してください。

## 考え方

並べ替えた真ん中が b と同じかを調べます。

## 小さい例で確認

入力
```text
5 3 2
```

出力
```text
Yes
```

2, 3, 5 の真ん中です。

## コード

```python
a, b, c = map(int, input().split())
print("Yes" if sorted([a, b, c])[1] == b else "No")
```

計算量：O(1)

## 間違えやすいところ

- a が c より大きい場合もあります。

## 覚えておきたいこと

中央値は**並べて真ん中**。
