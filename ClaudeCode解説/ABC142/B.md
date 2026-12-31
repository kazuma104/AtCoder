# ABC142 B - Roller Coaster

[問題ページ](https://atcoder.jp/contests/abc142/tasks/abc142_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：条件に合う人数**

## 問題の要約

N 人の身長のうち、K 以上の人数を求めてください。

- N ≤ 10^5

## 考え方

1 人ずつくらべて数えます。

## 小さい例で確認

入力
```text
4 150
150 140 100 200
```

出力
```text
2
```

150 と 200 です。

## コード

```python
N, K = map(int, input().split())
print(sum(h >= K for h in map(int, input().split())))
```

計算量：O(N)

## 間違えやすいところ

- ちょうど K の人も乗れます。

## 覚えておきたいこと

条件に合う個数は `sum(条件 for …)`。
