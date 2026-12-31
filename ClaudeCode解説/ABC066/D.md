# ABC066 D - 11

[問題ページ](https://atcoder.jp/contests/abc066/tasks/arc077_b) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：重複を引く**

## 問題の要約

1〜n が全部含まれる、長さ n+1 の数列があります（1つの数だけが2回出る）。長さ k の部分列が何種類あるかを、k = 1〜n+1 について求めてください。10^9+7 で割った余りです。

- n ≤ 10^5

## 考え方

### 位置で数える

位置の選び方は `C(n+1, k)` 通りです。しかし、2回出る数 x のせいで、同じ数列を2回数えることがあります。

### 重複するのはどんなとき？

2つの x の位置を l と r（l < r）とします。同じ数列になるのは、次の2つの選び方です。

- 左の x だけを使い、l と r の**間からは1つも選ばない**
- 右の x だけを使い、l と r の間からは1つも選ばない

x 以外の k−1 個は、「l より左」と「r より右」から選びます。その個数は `(l の左の個数) + (r の右の個数)` で、これを m とすると、重複は `C(m, k−1)` 通りです。

```
答え = C(n+1, k) − C(m, k−1)
```

## 小さい例で確認

入力
```text
2
1 2 1
```

出力
```text
2
3
1
```

m = 0 です。k=1 は 3−1 = 2、k=2 は 3−0 = 3（12, 11, 21）、k=3 は1通りです。

## コード

```python
n = int(input())
a = list(map(int, input().split()))
MOD = 10**9 + 7

# 2回出る数の位置 l, r を探す
place = {}
for i, x in enumerate(a):
    if x in place:
        l, r = place[x], i
    place[x] = i
m = l + (n - r)  # l より左と、r より右の個数

fact = [1] * (n + 2)
for i in range(1, n + 2):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * (n + 2)
inv[n + 1] = pow(fact[n + 1], MOD - 2, MOD)
for i in range(n + 1, 0, -1):
    inv[i - 1] = inv[i] * i % MOD


def comb(p, q):
    if q < 0 or q > p:
        return 0
    return fact[p] * inv[q] % MOD * inv[p - q] % MOD


for k in range(1, n + 2):
    print((comb(n + 1, k) - comb(m, k - 1)) % MOD)
```

計算量：O(n)

## 間違えやすいところ

- 選ぶ個数が m より多いとき、組み合わせは 0 です。

## 覚えておきたいこと

種類を数えるときは、**全部数えてから重複を引く**。
