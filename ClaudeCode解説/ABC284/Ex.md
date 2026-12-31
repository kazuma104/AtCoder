# ABC284 Ex - Count Unlabeled Graphs

[問題ページ](https://atcoder.jp/contests/abc284/tasks/abc284_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：並べ替えても変わらないものを数える**

## 問題の要約

番号のない N 頂点のグラフの各頂点に、1〜K の数を書きます（どの数も1回以上使う）。頂点の並べ替えで同じになるものは同じと見るとき、何通りですか（素数 P で割った余り）。

- N ≤ 30

## 考え方

### バーンサイドの補題

「並べ替えて同じになるものは1つと数える」ときは、

```
答え = （全部の並べ替えについて、「その並べ替えで変わらないもの」の個数の合計）÷ N!
```

です。

### 並べ替えの形

並べ替えは、いくつかの**輪**（1→3→5→1 のように回るもの）に分かれます。変わらないものの個数は、輪の長さの組だけで決まります。

- 数の書き方：同じ輪の頂点には同じ数を書く。輪が c 個なら、「c 個に K 種類の数を、全部使って書く方法」
- 辺の付け方：一緒に動く辺は、全部あるか全部ないか。一緒に動く辺のグループの数は、
  - 長さ l の輪の中：`l ÷ 2`（切り捨て）
  - 長さ a と b の輪の間：`gcd(a, b)`

  なので、`2^(グループの数)` 通り

輪の長さの組は「N をいくつかの数の和に分ける方法」で、N = 30 でも **5604 通り**しかありません。

同じ組になる並べ替えの個数は `N! ÷ Π(l^m × m!)`（m は長さ l の輪の個数）です。

全部使う書き方は、包除原理で `Σ_j (−1)^(K−j) C(K, j) j^c` です。

## 小さい例で確認

入力
```text
2 1 998244353
```

出力
```text
2
```

辺があるかないかの2通りです。

## コード

```python
from math import gcd, comb, factorial

N, K, P = map(int, input().split())
# c 個の輪に、K 種類の数を全部使って書く方法
onto = [sum((-1) ** (K - j) * comb(K, j) * j**c for j in range(K + 1)) % P for c in range(N + 1)]
ans = 0


def search(rest, largest, cycles, groups, size):
    # rest: 残りの頂点、largest: 次の輪の長さの上限、size: Π(l^m × m!)
    global ans
    if rest == 0:
        ans += onto[len(cycles)] * pow(2, groups, P) * pow(size, P - 2, P)
        return
    if largest == 0:
        return
    l = largest
    m = 0
    while True:  # 長さ l の輪を m 個使う
        search(rest, l - 1, cycles, groups, size * l**m * factorial(m))
        if rest < l:
            break
        groups += l // 2 + sum(gcd(l, x) for x in cycles)
        cycles = cycles + [l]
        rest -= l
        m += 1


search(N, N, [], 0, 1)
print(ans % P)
```

計算量：O(分け方の数 × N)

## 間違えやすいところ

- 頂点に書いた数も、並べ替えと一緒に動きます。同じ輪の頂点は、全部同じ数でなければなりません。

## 覚えておきたいこと

「並べ替えて同じ」を数えるなら**バーンサイドの補題**。輪の長さの組でまとめる。
