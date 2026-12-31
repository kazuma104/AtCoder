# ABC410 A - G1

[問題ページ](https://atcoder.jp/contests/abc410/tasks/abc410_a) ／ [コード](./A.py) ／ [一覧へ戻る](../README.md)

**使う考え方：出られるレースを数える**

## 問題の要約

N 個のレースには、それぞれ A_i 歳以下の馬が出られます。K 歳の馬が出られるレースの数を求めてください。

## 考え方

`K ≤ A_i` のものを数えます。

## 小さい例で確認

入力
```text
5
3 1 4 1 5
4
```

出力
```text
2
```

4 歳以下と 5 歳以下のレースです。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
K = int(input())
print(sum(K <= a for a in A))
```

計算量：O(N)

## 間違えやすいところ

- ちょうど同じ年齢も出られます。

## 覚えておきたいこと

個数は `sum(条件 for …)`。
