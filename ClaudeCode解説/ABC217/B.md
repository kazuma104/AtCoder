# ABC217 B - AtCoder Quiz

[問題ページ](https://atcoder.jp/contests/abc217/tasks/abc217_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：残りの1つを探す**

## 問題の要約

`ABC`, `ARC`, `AGC`, `AHC` のうち 3 つが与えられます。残りの 1 つを出力してください。

## 考え方

4 つの集合から、与えられた 3 つを引きます。残った 1 つを `pop()` で取り出します。

## 小さい例で確認

入力
```text
ARC
AGC
AHC
```

出力
```text
ABC
```

ABC がありません。

## コード

```python
rest = {"ABC", "ARC", "AGC", "AHC"} - {input() for _ in range(3)}
print(rest.pop())
```

計算量：O(1)

## 間違えやすいところ

- 集合をそのまま出力すると、`{'ABC'}` のような形になります。

## 覚えておきたいこと

残りは**集合の引き算**。
