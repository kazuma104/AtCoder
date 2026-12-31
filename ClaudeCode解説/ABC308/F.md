# ABC308 F - Vouchers

[問題ページ](https://atcoder.jp/contests/abc308/tasks/abc308_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：安い商品から順に、使えるクーポンの中で一番お得なものを使う**

## 問題の要約

N 個の商品（定価 P_i）と、M 枚のクーポン（定価 L_i 円以上の商品が D_i 円引き）があります。1つの商品に使えるのは1枚までです。全部買うのに必要な最小の金額を求めてください。

- N, M ≤ 2×10^5

## 考え方

商品を**安い順**に見ていきます。安い商品に使えるクーポンは、それより高い商品にも使えます。だから、安い順に見ると、使えるクーポンは増えるだけです。

商品 P に対して、

1. `L ≤ P` のクーポンを全部、「使えるクーポン」の箱に入れる
2. 箱の中で、D が**一番大きい**ものを使う

とすればよいです。箱は、一番大きいものをすぐに取り出せる**ヒープ**にします。

安い商品で一番お得なクーポンを使ってしまってもよい理由は、後の高い商品で同じクーポンを使っても、割引は同じ D 円だからです。残ったクーポンは、後の商品でも使えます。

## 小さい例で確認

入力
```text
3 3
4 3 1
4 4 2
2 3 1
```

出力
```text
4
```

定価1は使えず、定価3は1円引き、定価4は3円引きで、1 + 2 + 1 です。

## コード

```python
from heapq import heappush, heappop

N, M = map(int, input().split())
P = sorted(map(int, input().split()))
L = list(map(int, input().split()))
D = list(map(int, input().split()))
coupons = sorted(zip(L, D), reverse=True)
usable = []
total = sum(P)
for p in P:
    while coupons and coupons[-1][0] <= p:
        heappush(usable, -coupons.pop()[1])
    if usable:
        total += heappop(usable)
print(total)
```

計算量：O((N + M) log(N + M))

## 間違えやすいところ

- 高い商品から見ると、「高い商品にしか使えないクーポン」を先に使うべきかで迷います。安い順なら迷いません。

## 覚えておきたいこと

条件が「〜以上」のときは、**条件の厳しい（小さい）ものから順に**、使えるものを増やしていく。
