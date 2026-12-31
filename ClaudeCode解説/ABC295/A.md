# ABC295 A - Probably English

[問題ページ](https://atcoder.jp/contests/abc295/tasks/abc295_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：決まった単語があるか**

## 問題の要約

N 個の単語の中に、`and, not, that, the, you` のどれかがあれば `Yes`、なければ `No` を出力してください。

## 考え方

2 つの集合に共通するものがあるかを調べます。`&` の結果が空でなければ `Yes` です。

## 小さい例で確認

入力
```text
4
in that case you
```

出力
```text
Yes
```

that と you があります。

## コード

```python
N = int(input())
W = set(input().split())
print("Yes" if W & {"and", "not", "that", "the", "you"} else "No")
```

計算量：O(N)

## 間違えやすいところ

- 単語の一部に含まれるだけではいけません。

## 覚えておきたいこと

共通するものは**集合の `&`**。
