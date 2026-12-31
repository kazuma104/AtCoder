# ABC216 H - Random Robots

[問題ページ](https://atcoder.jp/contests/abc216/tasks/abc216_h) ／ [コード](./H.py) ／ [一覧へ戻る](../README.md)

**使う考え方：交わらない道と行列式**

## 問題の要約

K 個のロボットが数直線の上にいます。毎回、それぞれが確率 1/2 で1つ進みます。N 回の間、一度もぶつからない確率を求めてください（mod 998244353）。

- K ≤ 10、N ≤ 1000、座標 ≤ 1000

## 考え方

### 交わらない道（LGV の公式）

ロボットの動きを、時間と場所の平面の「道」と考えます。ぶつからないとは、K 本の道が**1つも交わらない**ことです。

交わらない道の数は、「どのロボットがどのゴールに行くか」の全部の順列について、

```
(順列の符号) × (それぞれの道の数の積)
```

を足せば求まることが知られています。交わる道の組は、交わった所で行き先を入れ替えたものと打ち消し合って、0 になるからです。

### ゴールを左から決める

ゴールの場所は決まっていないので、場所 y を左から順に見て、「ここに着くロボット」を決めていきます。

`dp[着くロボットが決まった集合]` = 符号付きの合計

ロボット i を y に割り当てると、道の数は `C(N, y − x_i)` 通りです。符号は、「すでに決まった中で、i より**番号の大きい**ロボットの数」が奇数ならマイナスです（順番の入れ替わりの数）。

1つの場所には1つのロボットしか着けません。集合についての計算は、numpy でまとめて行います。

最後に、動き方の総数 `2^(NK)` で割ります。

## 小さい例で確認

入力
```text
2 1
0 1
```

出力
```text
249561089
```

左だけが進むとぶつかるので、確率は 3/4 です。

## コード

```python
import numpy as np

K, N = map(int, input().split())
X = list(map(int, input().split()))
MOD = 998244353

# C(N, r)
comb = [1]
for r in range(1, N + 1):
    comb.append(comb[-1] * (N - r + 1) % MOD * pow(r, MOD - 2, MOD) % MOD)

FULL = 1 << K
without = []  # ロボット i を含まない集合
sign = []  # i を加えるときの符号
for i in range(K):
    sets = [s for s in range(FULL) if not s >> i & 1]
    without.append(np.array(sets))
    sign.append(np.array([(-1)**bin(s >> i).count("1") for s in sets]))

dp = np.zeros(FULL, dtype=np.int64)
dp[0] = 1
for y in range(X[0], X[-1] + N + 1):
    new = dp.copy()
    for i in range(K):
        if 0 <= y - X[i] <= N:
            s = without[i]
            new[s | 1 << i] += dp[s] * comb[y - X[i]] % MOD * sign[i]
    dp = new % MOD
print(int(dp[-1]) * pow(pow(2, N * K, MOD), MOD - 2, MOD) % MOD)
```

計算量：O((N + 座標) × K × 2^K)

## 間違えやすいところ

- 隣のロボットとすれ違うことはなく、必ず同じ場所に来てぶつかるので、「交わらない道」で考えられます。

## 覚えておきたいこと

「ぶつからない」確率は、**LGV の公式**（順列の符号付きの合計）で求める。
