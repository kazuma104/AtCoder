# ABC208 C - Fair Candy Distribution

[問題ページ](https://atcoder.jp/contests/abc208/tasks/abc208_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：商と余り**

## 問題の要約

K 個のお菓子を、N 人に配ります。N 個以上ある間は全員に1個ずつ、足りなくなったら国民番号の小さい人から1個ずつ配ります。それぞれ何個もらいますか。

- N ≤ 2×10^5、K ≤ 10^18

## 考え方

全員に配る回数は `K ÷ N` の商です。残りは `K ÷ N` の余りの個数なので、番号の小さい方からその人数が、もう1個もらえます。

番号を小さい順に並べ、「何番目の人までもらえるか」の境目の番号を調べれば、すぐ判定できます。

## 小さい例で確認

入力
```text
3 4
5 1 9
```

出力
```text
1
2
1
```

全員に1個ずつ、残りの1個は番号1の人へ。

## コード

```python
N, K = map(int, input().split())
A = list(map(int, input().split()))
base, extra = divmod(K, N)
border = sorted(A)[extra - 1] if extra > 0 else 0
for a in A:
    print(base + 1 if a <= border else base)
```

計算量：O(N log N)

## 間違えやすいところ

- 余りが 0 のとき、`[-1]`（最後の人）を見てしまわないようにします。

## 覚えておきたいこと

同じことの繰り返しは、**商と余り**でまとめる。
