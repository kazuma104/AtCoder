# ABC310 B - Strictly Superior

[問題ページ](https://atcoder.jp/contests/abc310/tasks/abc310_b) ／ [コード](./B.py) ／ [一覧へ戻る](../README.md)

**使う考え方：条件をそのまま調べる**

## 問題の要約

N 個の商品に、値段 P_i と機能の集まり F_i があります。次を全部満たす i, j があれば `Yes`、なければ `No` を出力してください。

- `P_i ≥ P_j`
- j は、i の機能を全部持つ
- `P_i > P_j`、または、j は i にない機能を持つ

- N, M ≤ 100

## 考え方

組は 1 万通りなので、全部調べます。機能を集合にしておくと、「i の機能を j が全部持つ」は `F_i <= F_j`（部分集合）で調べられます。

全部持っているときに「i にない機能を持つ」は、`F_i != F_j` と同じです。

## 小さい例で確認

入力
```text
5 6
10000 2 1 3
15000 3 1 2 4
30000 3 1 3 5
35000 2 1 5
100000 6 1 2 3 4 5 6
```

出力
```text
Yes
```

4 番目より 3 番目の方が、安くて機能も多いです。

## コード

```python
N, M = map(int, input().split())
items = []
for _ in range(N):
    P, C, *F = map(int, input().split())
    items.append((P, set(F)))
ok = False
for p, f in items:
    for q, g in items:
        if p >= q and f <= g and (p > q or f != g):
            ok = True
print("Yes" if ok else "No")
```

計算量：O(N² M)

## 間違えやすいところ

- 同じ値段で、同じ機能のものは当てはまりません。

## 覚えておきたいこと

部分集合かどうかは、集合の `<=`。
