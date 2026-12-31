# ABC150 A - 500 Yen Coins

[問題ページ](https://atcoder.jp/contests/abc150/tasks/abc150_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：合計をくらべる**

## 問題の要約

500 円玉が K 枚あります。合計が X 円以上なら `Yes`、そうでなければ `No` を出力してください。

## 考え方

`500 × K >= X` を調べます。

## 小さい例で確認

入力
```text
2 900
```

出力
```text
Yes
```

1000 円は 900 円以上です。

## コード

```python
K, X = map(int, input().split())
print("Yes" if 500 * K >= X else "No")
```

計算量：O(1)

## 間違えやすいところ

- ちょうど同じ金額も `Yes` です。

## 覚えておきたいこと

「以上」は `>=`。
