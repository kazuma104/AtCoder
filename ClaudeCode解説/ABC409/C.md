# ABC409 C - Equilateral Triangle

[問題ページ](https://atcoder.jp/contests/abc409/tasks/abc409_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：円周の3分の1ずつ離れた場所の個数を掛ける**

## 問題の要約

円周の長さが L の円の上に、N 個の点があります。3つの点が正三角形になる組は何個ですか。

- L, N ≤ 3×10^5

## 考え方

正三角形になるのは、3つの点が、円周を**ちょうど3等分**しているときです。場所は全部整数なので、L が 3 で割り切れなければ 0 個です。

`count[x]` = 場所 x にある点の個数、`t = L ÷ 3` とすると、`x = 0 〜 t − 1` について、

```
count[x] × count[x + t] × count[x + 2t]
```

を足せばよいです。x を最初の3分の1だけにすれば、同じ三角形を1回だけ数えます。

## 小さい例で確認

入力
```text
5 6
2 2 2 1
```

出力
```text
2
```

場所は 0, 2, 4, 0, 1 です。0 は2点あり、0・2・4 で2組できます。

## コード

```python
N, L = map(int, input().split())
count = [0] * L
x = 0
count[0] = 1
for d in map(int, input().split()):
    x = (x + d) % L
    count[x] += 1
ans = 0
if L % 3 == 0:
    t = L // 3
    for x in range(t):
        ans += count[x] * count[x + t] * count[x + 2 * t]
print(ans)
```

計算量：O(N + L)

## 間違えやすいところ

- 同じ場所に、いくつも点があることがあります。

## 覚えておきたいこと

円周の点は、**場所ごとの個数**にまとめて、等間隔の場所を掛ける。
