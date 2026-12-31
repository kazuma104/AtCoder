# ABC359 A - Count Takahashi

[問題ページ](https://atcoder.jp/contests/abc359/tasks/abc359_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：個数を数える**

## 問題の要約

N 個の `Takahashi` か `Aoki` のうち、`Takahashi` の個数を求めてください。

## 考え方

1 つずつ読んで、同じなら数えます。

## 小さい例で確認

入力
```text
3
Aoki
Takahashi
Takahashi
```

出力
```text
2
```

2 つです。

## コード

```python
N = int(input())
print(sum(input() == "Takahashi" for _ in range(N)))
```

計算量：O(N)

## 間違えやすいところ

- つづりを間違えないようにします。

## 覚えておきたいこと

条件に合う個数は `sum(条件 for …)`。
