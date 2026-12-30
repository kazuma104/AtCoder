# ABC262 E - Red and Blue Graph

[問題ページ](https://atcoder.jp/contests/abc262/tasks/abc262_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：次数の合計の偶奇を見る**

## 問題の要約

グラフの頂点を赤か青に塗ります。赤がちょうど K 個で、色の違う頂点を結ぶ辺が偶数本になる塗り方は何通りですか（998244353 で割った余り）。

- N, M ≤ 2×10^5

## 考え方

赤い頂点の**次数**（つながる辺の数）を全部足すと、

- 赤と赤を結ぶ辺は2回数える
- 赤と青を結ぶ辺は1回数える

だから、`赤の次数の合計 = 2 × (赤赤の辺) + (赤青の辺)` です。赤青の辺が偶数 ⇔ 赤の次数の合計が偶数 ⇔ **赤い頂点のうち、次数が奇数のものが偶数個**、となります。

次数が奇数の頂点が `odd` 個あるとき、その中から偶数個 i 個、残りの `N − odd` 個から K − i 個を選びます。

```
Σ_{i が偶数} C(odd, i) × C(N − odd, K − i)
```

## 小さい例で確認

入力
```text
3 2 1
1 2
2 3
```

出力
```text
1
```

次数が偶数の頂点2だけを赤くすると、赤青の辺は2本です。

## コード

```python
import sys
input = sys.stdin.readline

N, M, K = map(int, input().split())
MOD = 998244353
degree = [0] * (N + 1)
for _ in range(M):
    u, v = map(int, input().split())
    degree[u] += 1
    degree[v] += 1
odd = sum(d % 2 for d in degree)

fact = [1] * (N + 1)
for i in range(1, N + 1):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * (N + 1)
inv[N] = pow(fact[N], MOD - 2, MOD)
for i in range(N, 0, -1):
    inv[i - 1] = inv[i] * i % MOD


def comb(n, k):
    if k < 0 or k > n:
        return 0
    return fact[n] * inv[k] % MOD * inv[n - k] % MOD


print(sum(comb(odd, i) * comb(N - odd, K - i) for i in range(0, K + 1, 2)) % MOD)
```

計算量：O(N + M)

## 間違えやすいところ

- 選べない個数の組み合わせは 0 通りです。

## 覚えておきたいこと

「境目の辺の本数の偶奇」は、**次数の合計の偶奇**と同じ。
