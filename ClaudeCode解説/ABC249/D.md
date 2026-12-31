# ABC249 D - Index Trio

[問題ページ](https://atcoder.jp/contests/abc249/tasks/abc249_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：かけ算に直して、個数で数える**

## 問題の要約

数列 A について、`A_i ÷ A_j = A_k` となる組 (i, j, k) は何個ありますか。

- N, A_i ≤ 2×10^5

## 考え方

式を `A_i = A_j × A_k` に直します。

値ごとの個数を `count[v]` とすると、x × y = z となる x, y について、`count[x] × count[y] × count[z]` を足せばよいです。

x を決めると、y は `z = xy ≤ 2×10^5` の範囲だけなので、`2×10^5 ÷ x` 個です。全部の x で合計すると、`M × (1 + 1/2 + 1/3 + …)` ≒ `M log M` で、約240万回です。

## 小さい例で確認

入力
```text
3
2 3 6
```

出力
```text
2
```

6 ÷ 2 = 3 と 6 ÷ 3 = 2 です。

## コード

```python
N = int(input())
A = list(map(int, input().split()))
MAX = max(A)
count = [0] * (MAX + 1)
for a in A:
    count[a] += 1
ans = 0
for x in range(1, MAX + 1):
    if count[x]:
        for y in range(1, MAX // x + 1):
            ans += count[x] * count[y] * count[x * y]
print(ans)
```

計算量：O(N + M log M)

## 間違えやすいところ

- 割り切れない組（7 ÷ 2 など）は、かけ算に直すと自然に除かれます。

## 覚えておきたいこと

`x × y ≤ M` の組は、**全部で M log M 個くらい**しかない。
