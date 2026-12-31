# ABC171 B - Mix Juice

[問題ページ](https://atcoder.jp/contests/abc171/tasks/abc171_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：安い順に K 個**

## 問題の要約

N 種類の果物の値段があります。K 種類を 1 個ずつ買うときの、合計の最小を求めてください。

## 考え方

小さい順に並べて、先頭の K 個を足します。

## 小さい例で確認

入力
```text
5 3
50 100 80 120 80
```

出力
```text
210
```

50 + 80 + 80 です。

## コード

```python
N, K = map(int, input().split())
p = sorted(map(int, input().split()))
print(sum(p[:K]))
```

計算量：O(N log N)

## 間違えやすいところ

- 同じ種類を何個も買うことはできません。

## 覚えておきたいこと

合計の最小は、**小さい順に K 個**。
