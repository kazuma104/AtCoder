# ABC060 A - Shiritori

[問題ページ](https://atcoder.jp/contests/abc060/tasks/abc060_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最後と最初の文字**

## 問題の要約

3 つの単語 A, B, C が、この順でしりとりになっているなら `YES`、なっていないなら `NO` を出力してください。

## 考え方

「A の最後と B の最初が同じ」かつ「B の最後と C の最初が同じ」を調べます。最後の文字は `[-1]` です。

## 小さい例で確認

入力
```text
rng gorilla apple
```

出力
```text
YES
```

g と g、a と a がつながります。

## コード

```python
A, B, C = input().split()
print("YES" if A[-1] == B[0] and B[-1] == C[0] else "NO")
```

計算量：O(1)

## 間違えやすいところ

- 2 つの条件の、両方が必要です。

## 覚えておきたいこと

両方の条件は `and`。
