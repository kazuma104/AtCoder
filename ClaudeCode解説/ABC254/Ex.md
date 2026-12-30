# ABC254 Ex - Multiply or Divide by 2

[問題ページ](https://atcoder.jp/contests/abc254/tasks/abc254_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大きいものから合わせる**

## 問題の要約

A と B はそれぞれ N 個の数の集まりです。A の数を1つ選んで「2倍にする」か「2で割って切り捨てる」操作を繰り返し、A を B と同じ集まりにします。最小の回数を求めてください（無理なら −1）。

- N ≤ 10^5、数 ≤ 10^9

## 考え方

A の数を2倍にする代わりに、**B の数を半分にする**（偶数のときだけ）と考えても、回数は同じです。

A と B のそれぞれの**一番大きいもの** a, b をくらべます。

- a = b → この2つを組にして、両方取り除く
- a > b → a はどの B よりも大きいので、必ず小さくしなければならない。a を `a ÷ 2` にする（1回）
- a < b → b と組になる A の数は、最後に必ず2倍にしなければならない。b を `b ÷ 2` にする（1回）。b が奇数なら無理なので −1

これを、両方が空になるまで繰り返します。一番大きいものを取り出すのは、ヒープを使います（マイナスにして入れる）。

## 小さい例で確認

入力
```text
2
3 5
2 6
```

出力
```text
2
```

5 → 2、3 → 6 の2回です。

## コード

```python
from heapq import heapify, heapreplace, heappop

N = int(input())
A = [-int(x) for x in input().split()]  # マイナスにして、大きい順に取り出す
B = [-int(x) for x in input().split()]
heapify(A)
heapify(B)
ans = 0
while A:
    a, b = -A[0], -B[0]
    if a == b:
        heappop(A)
        heappop(B)
    elif a > b:
        heapreplace(A, -(a // 2))
        ans += 1
    elif b % 2 == 0:
        heapreplace(B, -(b // 2))
        ans += 1
    else:
        ans = -1
        break
print(ans)
```

計算量：O(N log N log(最大値))

## 間違えやすいところ

- 「÷2 の切り捨て」は元にもどせませんが、「×2」は逆向きに見れば、偶数を半分にすることです。

## 覚えておきたいこと

2つの集まりを合わせる問題は、**一番大きいもの同士**をくらべると、やることが1つに決まる。
