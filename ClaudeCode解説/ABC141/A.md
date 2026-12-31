# ABC141 A - Weather Prediction

[問題ページ](https://atcoder.jp/contests/abc141/tasks/abc141_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：次のものを表から引く**

## 問題の要約

天気は、Sunny → Cloudy → Rainy → Sunny … と変わります。今日の天気から、明日の天気を求めてください。

## 考え方

リストに順番に入れておき、今日の場所の次（3 で割った余りで、ぐるぐる回す）を出力します。

## 小さい例で確認

入力
```text
Sunny
```

出力
```text
Cloudy
```

Sunny の次は Cloudy です。

## コード

```python
W = ["Sunny", "Cloudy", "Rainy"]
print(W[(W.index(input()) + 1) % 3])
```

計算量：O(1)

## 間違えやすいところ

- Rainy の次は、先頭の Sunny にもどります。

## 覚えておきたいこと

くり返しの「次」は `(今 + 1) % 個数`。
