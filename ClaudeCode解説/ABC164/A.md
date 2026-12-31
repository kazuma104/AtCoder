# ABC164 A - Sheep and Wolves

[問題ページ](https://atcoder.jp/contests/abc164/tasks/abc164_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大小をくらべる**

## 問題の要約

羊が S 匹、狼が W 匹います。狼が羊の数以上なら `unsafe`、そうでなければ `safe` を出力してください。

## 考え方

`W >= S` かを調べます。

## 小さい例で確認

入力
```text
4 5
```

出力
```text
unsafe
```

狼の方が多いです。

## コード

```python
S, W = map(int, input().split())
print("unsafe" if W >= S else "safe")
```

計算量：O(1)

## 間違えやすいところ

- 同じ数のときも `unsafe` です。

## 覚えておきたいこと

「以上」は `>=`。
