# ABC332 A - Online Shopping

[問題ページ](https://atcoder.jp/contests/abc332/tasks/abc332_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：送料の条件**

## 問題の要約

N 種類の商品を、それぞれ P_i 円で Q_i 個買います。合計が S 円以上なら送料は 0 円、そうでなければ K 円です。払う金額を求めてください。

## 考え方

商品の合計を計算し、S より小さければ K を足します。

## 小さい例で確認

入力
```text
2 2000 500
1000 1
100 6
```

出力
```text
2100
```

1600 円なので、送料 500 円がかかります。

## コード

```python
N, S, K = map(int, input().split())
total = 0
for _ in range(N):
    P, Q = map(int, input().split())
    total += P * Q
if total < S:
    total += K
print(total)
```

計算量：O(N)

## 間違えやすいところ

- ちょうど S 円なら、送料は無料です。

## 覚えておきたいこと

条件は**合計が出てから**調べる。
