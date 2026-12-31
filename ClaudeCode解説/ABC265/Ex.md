# ABC265 Ex - No-capture Lance Game

[問題ページ](https://atcoder.jp/contests/abc265/tasks/abc265_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：有利さの数と、山崩しに分ける**

## 問題の要約

H×W の盤の各行に、先手と後手の香車が1枚ずつあります。先手は左へ、後手は右へ好きなだけ動かせます（飛びこせない）。動かせなくなった方が負けです。先手が勝つ最初の置き方は何通りですか（998244353 で割った余り）。

- H ≤ 8000、W ≤ 30

## 考え方

### 行の種類

- **後手が左、先手が右**：お互いに向かい合っています。間の空きマスが g 個で、どちらが動いても空きが減ります。これは、石が g 個の**山崩し（ニム）**の山と同じです。
- **先手が左、後手が右**：お互いに邪魔をせず、自由に動けます。先手は最大 `j − 1` 回、後手は最大 `W − i` 回動けます。「先手の余裕の差」は `(j − 1) − (W − i)` です。

### 勝ち負け

余裕の差の合計を S、山崩しの XOR を X とします。

- S > 0 → 先手の勝ち（余裕のある方が勝つ）
- S < 0 → 先手の負け
- S = 0 → 山崩しの勝負になるので、X ≠ 0 なら先手（先に動く方）の勝ち

### 数え方

左右をひっくり返すと S の符号が反対になるので、S > 0 と S < 0 の数は同じです。全体を T、S = 0 の数を N0、S = 0 で X = 0 の数を N00 とすると、

```
答え = (T − N0) ÷ 2 + (N0 − N00)
```

### N0 と N00

1行分の「差が d の置き方の数」を x^d の係数にした式を f(x) とします。XOR が 0 のものだけを数えるには、**アダマール変換**を使います。k = 0〜31 のそれぞれについて、山崩しの行の数を符号付きで足した値を h_k とすると、

```
N00 = (1/32) Σ_k [x^0] (f(x) + h_k)^H、 N0 = [x^0] (f(x) + h_0)^H
```

x^0 の係数は、1の L 乗根（L = 2^18、mod の世界で L 乗すると 1 になる数）を x に全部入れて、平均をとれば求まります。値を H 乗するだけなので、numpy で速く計算できます。

## 小さい例で確認

入力
```text
1 3
```

出力
```text
2
```

1つは「先手が右端、後手が左端」で間が1マスの形、もう1つは先手に余裕がある形です。

## コード

```python
import numpy as np

H, W = map(int, input().split())
MOD = 998244353
L = 1 << 18  # (W-2) * H より大きい

# x = 1 の L 乗根を全部並べる
root = pow(3, (MOD - 1) // L, MOD)
x = np.ones(1, dtype=np.int64)
step = root
while len(x) < L:  # x[i] = root^i を倍々に作る
    x = np.concatenate([x, x * pow(root, len(x), MOD) % MOD])

# 先手が左：余裕の差が d の置き方の数
ways = [0] * (2 * W)
for j in range(1, W + 1):  # 先手
    for i in range(j + 1, W + 1):  # 後手
        ways[(j - 1) - (W - i) + W] += 1
value = np.zeros(L, dtype=np.int64)
for c in reversed(ways):  # まとめて代入する（ホーナー法）
    value = (value * x + c) % MOD
# 指数を W だけ大きくしていたので、もどす（x^(-W) = x^(L-W)）
shift = x[(-W * np.arange(L)) % L]
value = value * shift % MOD


def power(a, n):
    result = np.ones_like(a)
    while n:
        if n & 1:
            result = result * a % MOD
        a = a * a % MOD
        n >>= 1
    return result


memo = {}
inv_L = pow(L, MOD - 2, MOD)


def constant(h):  # (f(x) + h)^H の x^0 の係数
    if h not in memo:
        memo[h] = int(power((value + h) % MOD, H).sum() % MOD) * inv_L % MOD
    return memo[h]


N00 = 0
for k in range(32):
    # 後手が左：間の空きが g の置き方は W-1-g 通り
    h = sum((W - 1 - g) * (-1) ** bin(g & k).count("1") for g in range(W - 1))
    N00 += constant(h)
N00 = N00 * pow(32, MOD - 2, MOD) % MOD
N0 = constant(W * (W - 1) // 2)
T = pow(W * (W - 1), H, MOD)
half = (MOD + 1) // 2
print(((T - N0) * half + N0 - N00) % MOD)
```

計算量：O(32 × L log H)

## 間違えやすいところ

- 山崩しの行は、余裕の差に影響しません（S = 0 のときだけ勝ち負けを決める）。

## 覚えておきたいこと

「自分だけが動ける回数」は**数**、「どちらも動ける所」は**山崩し**。数が 0 のときだけ山崩しで決まる。
