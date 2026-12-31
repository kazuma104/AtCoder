# ABC444 G - Kyoen

[問題ページ](https://atcoder.jp/contests/abc444/tasks/abc444_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ガウス整数の素因数分解と、余りの世界の集計**

## 問題の要約

中心 (A/C, B/C)、半径 √N/C の円の上にある、x も y も整数の点の個数を、998244353 で割った余りで求めてください。N は素因数分解 `Π P_i^{E_i}` で与えられます。

- P_i ≤ 100、E_i ≤ 10^18、C ≤ 50

## 考え方

### 式を直す

点 (x, y) が円の上にあるのは、`u = C x − A`、`v = C y − B` として `u² + v² = N` のときです。だから、

- `u² + v² = N`
- `u ≡ −A`、`v ≡ −B`（C で割った余り）

となる (u, v) を数えます。(u, v) を (−u, −v) に変えれば、余りを A, B にしても個数は同じです。

### ガウス整数

`u + v i`（i は虚数単位）という数の世界でも、素因数分解ができます。`u² + v² = N` となる数は、次の積で全部、1回ずつ作れます。

- 1, i, −1, −i のどれか
- 2 について：`(1 + i)^E`（1 通り）
- 4 で割って 3 余る素数 p：`p^{E/2}`（E が奇数なら、1 つもない）
- 4 で割って 1 余る素数 p：`p = a² + b²` と書けて、`π = a + b i`、`π' = a − b i` として、`π^k π'^{E−k}`（k = 0〜E の E + 1 通り）

### 余りごとに数える

知りたいのは、積の u, v を C で割った余りだけです。余りは `C²` ≤ 2500 通りなので、**余りごとの個数**の表を持ちます。

素数 p の表 `S_E`（k = 0〜E の全部）は、E が 10^18 でも、2倍にする式で作れます。

```
S_{2m} = S_m × π'^m + S_{m−1} × π^{m+1}
S_{2m−1} = S_{m−1} × π'^m + S_{m−1} × π^m
S_{m+1} = S_m × π' + π^{m+1}
```

（S_m と S_{m−1} を、いつも組で持つ。）どれも、「1つの数を掛ける」だけなので、余りの表を移し替えるだけです。

最後に、素数ごとの表を掛け合わせます（余りの積ごとに個数を足す）。

## 小さい例で確認

入力
```text
0 0 1
1
5 1
```

出力
```text
8
```

x² + y² = 5 の点は (±1, ±2), (±2, ±1) です。

## コード

```python
import sys
import numpy as np

MOD = 998244353
data = list(map(int, sys.stdin.read().split()))
A, B, C = data[0], data[1], data[2]
size = C * C
U, V = np.divmod(np.arange(size), C)  # 番号 u * C + v を、余り (u, v) に直す


def times(t, u, v):  # 表 t の全部の数に、u + v i を掛けた表
    place = (U * u - V * v) % C * C + (U * v + V * u) % C
    high = np.bincount(place, t >> 15, size).astype(np.int64) % MOD
    low = np.bincount(place, t & 32767, size).astype(np.int64)
    return ((high << 15) + low) % MOD


def mul(x, y):
    return (x[0] * y[0] - x[1] * y[1]) % C, (x[0] * y[1] + x[1] * y[0]) % C


def power(x, n):
    r = (1 % C, 0)
    while n:
        if n & 1:
            r = mul(r, x)
        x = mul(x, x)
        n >>= 1
    return r


def single(x):  # 1 つの数だけの表
    t = np.zeros(size, dtype=np.int64)
    t[x[0] * C + x[1]] = 1
    return t


def split(p, E):  # p = a^2 + b^2 の素数の表
    for a in range(1, 10):
        for b in range(1, a):
            if a * a + b * b == p:
                x, y = (a % C, b % C), (a % C, -b % C)
    s = single((1 % C, 0))  # S_m
    before = np.zeros(size, dtype=np.int64)  # S_{m-1}
    m = 0
    for bit in bin(E)[2:]:
        # m -> 2 m
        s = (times(s, *power(y, m)) + times(before, *power(x, m + 1))) % MOD
        before = (times(before, *power(y, m)) + times(before, *power(x, m))) % MOD
        m *= 2
        if bit == "1":  # m -> m + 1
            before = s
            m += 1
            s = (times(s, *y) + single(power(x, m))) % MOD
    return s


ans = single((1 % C, 0))
ans = sum(times(ans, u, v) for u, v in ((1, 0), (0, 1), (-1, 0), (0, -1))) % MOD
for i in range(4, len(data), 2):
    p, E = data[i], data[i + 1]
    if p == 2:
        ans = times(ans, *power((1 % C, 1 % C), E))
    elif p % 4 == 3:
        ans = times(ans, *power((p % C, 0), E // 2)) * (E % 2 == 0)
    else:
        t = split(p, E)
        new = np.zeros(size, dtype=np.int64)
        for k in np.flatnonzero(t).tolist():
            new = (new + times(ans, k // C, k % C) * int(t[k])) % MOD
        ans = new
print(int(ans[A * C + B]))
```

計算量：O(素数の個数 × (C² log E + C⁴))

## 間違えやすいところ

- p が C と互いに素でないと、余りの世界で割り算ができません。割り算を使わない式で作ります。

## 覚えておきたいこと

`u² + v² = N` の数え上げは、**ガウス整数の素因数分解**。余りの条件は、余りごとの個数の表で持つ。
