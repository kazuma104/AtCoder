# ABC312 A - Chord

[問題ページ](https://atcoder.jp/contests/abc312/tasks/abc312_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：決まった文字列か**

## 問題の要約

文字列 S が `ACE, BDF, CEG, DFA, EGB, FAC, GBD` のどれかなら `Yes`、違えば `No` を出力してください。

## 考え方

7 つを集合に入れ、`in` で調べます。

## 小さい例で確認

入力
```text
ABC
```

出力
```text
No
```

どれとも違います。

## コード

```python
print("Yes" if input() in {"ACE", "BDF", "CEG", "DFA", "EGB", "FAC", "GBD"} else "No")
```

計算量：O(1)

## 間違えやすいところ

- 1 つの長い文字列にして `in` で調べると、間違って当てはまることがあります。

## 覚えておきたいこと

「どれかと同じ」は**集合の `in`**。
