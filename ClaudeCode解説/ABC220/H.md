# ABC220 H - Security Camera

[問題ページ](https://atcoder.jp/contests/abc220/tasks/abc220_h) ／ [コード](./H.py) ／ [一覧へ戻る](../README.md)

**使う考え方：半分全列挙とアダマール変換**

## 問題の要約

N 個の交差点に、カメラを置くか置かないか決めます。両端のどちらかにカメラがある道は「監視されている」とします。監視されている道が偶数本になる置き方は何通りですか。

- N ≤ 40

## 考え方

### カメラを置かない頂点で考える

監視されて**いない**道は、両端ともカメラがない道です。カメラを置かない頂点の集合を T とすると、T の中の辺の数 e(T) について、「M − e(T) が偶数」となる T を数えればよいです。

### ±1 の合計にする

`(−1)^e(T)` を全部の T について足した値を Z とすると、

```
e(T) が偶数の個数 = (2^N + Z) ÷ 2、奇数の個数 = (2^N − Z) ÷ 2
```

### 半分に分ける

頂点を前半と後半（20個ずつ）に分け、T = A ∪ B とします。

```
e(T) = e(A) + e(B) + (A と B の間の辺の数)
```

A と B の間の辺の数の偶奇は、「A とのつながりが奇数本の後半の頂点の集合 m(A)」を使うと、`m(A) と B の共通部分の個数の偶奇`です。

そこで、`g[z]` = `m(A) = z` となる A についての `(−1)^e(A)` の合計、とすると、

```
Z = Σ_B (−1)^e(B) × ( Σ_z g[z] × (−1)^(z と B の共通部分の個数) )
```

かっこの中は、ちょうど g の**アダマール変換**です。`2^20` = 約100万個なので、numpy で速く計算できます。

## 小さい例で確認

入力
```text
3 2
1 2
2 3
```

出力
```text
6
```

監視される道が 0 本になるのは「なし」の1通り、2本になるのは「2を含む」4通りと「1と3」の1通りで、合計6通りです。

## コード

```python
import numpy as np

N, M = map(int, input().split())
near = [0] * N
for _ in range(M):
    a, b = map(int, input().split())
    near[a - 1] |= 1 << (b - 1)
    near[b - 1] |= 1 << (a - 1)
H = N // 2  # 前半の頂点の数


def count_parity(x):
    # それぞれの数の、1 のビットの個数の偶奇
    x = x.copy()
    for s in (32, 16, 8, 4, 2, 1):
        x ^= x >> s
    return x & 1


def signs(vertices):
    # 集合ごとの、中の辺の数の偶奇
    sets = np.arange(1 << len(vertices), dtype=np.int64)
    odd = np.zeros(len(sets), dtype=np.int64)
    first = vertices[0]
    for i, v in enumerate(vertices):
        lower = near[v] >> first & ((1 << i) - 1)  # v より前の、隣の頂点
        odd ^= (sets >> i & 1) & count_parity(sets & lower)
    return odd


front = list(range(H))
back = list(range(H, N))
A = np.arange(1 << H, dtype=np.int64)
link = np.zeros(1 << H, dtype=np.int64)  # m(A)
for i, v in enumerate(back):
    link |= count_parity(A & (near[v] & ((1 << H) - 1))) << i

SIZE = 1 << (N - H)
g = np.bincount(link, weights=1 - 2 * signs(front), minlength=SIZE).astype(np.int64)
width = 1
while width < SIZE:  # アダマール変換
    block = g.reshape(-1, 2, width)
    g = np.stack([block[:, 0] + block[:, 1], block[:, 0] - block[:, 1]], axis=1).reshape(-1)
    width *= 2
Z = int((g * (1 - 2 * signs(back))).sum())
print((2**N + Z) // 2 if M % 2 == 0 else (2**N - Z) // 2)
```

計算量：O(2^(N/2) × N)

## 間違えやすいところ

- 求めるのは「監視されている道」が偶数なので、M が奇数のときは e(T) が奇数のものを数えます。

## 覚えておきたいこと

偶奇を数えるときは、**(−1) の累乗の合計**にすると、アダマール変換が使える。
