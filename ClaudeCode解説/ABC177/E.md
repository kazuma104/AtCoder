# ABC177 E - Coprime

[問題ページ](https://atcoder.jp/contests/abc177/tasks/abc177_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：素数ごとに倍数を数える**

## 問題の要約

N 個の数が、「どの2つも互いに素（pairwise）」「全体の最大公約数だけが1（setwise）」「どちらでもない（not）」のどれかを答えてください。

- N, A_i ≤ 10^6

## 考え方

**どの2つも互いに素**とは、「2つ以上の数を割り切る素数がない」ことです。

数の大きさは 10^6 以下なので、個数を数える配列を作り、2 以上のそれぞれの d について、**d の倍数が何個あるか**を数えます。2個以上ある d が1つでもあれば、pairwise ではありません。

倍数をたどる回数は、全部で約1400万回です。スライスの `sum` を使えば速く計算できます。d は素数だけで十分ですが、全部の d を調べても答えは同じです。

setwise かどうかは、全部の最大公約数を計算するだけです。

## 小さい例で確認

入力
```text
3
6 10 15
```

出力
```text
setwise coprime
```

2つずつは互いに素ではありませんが、全体の最大公約数は1です。

## コード

```python
from math import gcd

N = int(input())
A = list(map(int, input().split()))
SIZE = max(A) + 1
count = [0] * SIZE
for a in A:
    count[a] += 1

pairwise = all(sum(count[d::d]) <= 1 for d in range(2, SIZE))

g = 0
for a in A:
    g = gcd(g, a)

if pairwise:
    print("pairwise coprime")
elif g == 1:
    print("setwise coprime")
else:
    print("not coprime")
```

計算量：O(最大値 × log(最大値))

## 間違えやすいところ

- 1 は何個あっても、互いに素の条件を壊しません。

## 覚えておきたいこと

「互いに素」は、**同じ素数の倍数が2つないか**を数える。
