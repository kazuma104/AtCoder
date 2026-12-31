# ABC265 E - Warp

[問題ページ](https://atcoder.jp/contests/abc265/tasks/abc265_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3種類の回数で場所が決まる**

## 問題の要約

原点から、3種類の移動 (A,B), (C,D), (E,F) のどれかを N 回行います。M 個の障害物の場所には行けません。経路は何通りですか（998244353 で割った余り）。

- N ≤ 300、M ≤ 10^5

## 考え方

今の場所は、3種類の移動を**それぞれ何回したか** (i, j, k) だけで決まります。順番は関係ありません。

i + j + k = n（今までの回数）なので、n ごとに (i, j) の表を持てばよいです。

`dp[i][j]` = n 回移動して、1つ目を i 回、2つ目を j 回使った経路の数

n を1つ増やすと、(i−1, j)、(i, j−1)、(i, j)（3つ目を使う）から来ます。障害物の場所なら 0 にします。

状態は全部で約450万個です。numpy でまとめて計算します。障害物は、座標を1つの数に直して小さい順に並べ、二分探索（`np.searchsorted`）でまとめて調べます。

## 小さい例で確認

入力
```text
2 1
1 0
0 1
1 1
1 1
```

出力
```text
4
```

1回目に (1,1) へは行けません。(1,0) か (0,1) に進み、2回目に (1,1) になるものを除くと、2通りずつです。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M = int(data[0]), int(data[1])
A, B, C, D, E, F = data[2:8]
MOD = 998244353
BASE = 10**9


def key(x, y):  # 座標を 1 つの数にする
    return (x + BASE) * (2 * BASE + 1) + (y + BASE)


walls = np.sort(key(data[8::2], data[9::2]))
walls = np.append(walls, 9 * 10**18)  # 番兵

dp = np.zeros((N + 2, N + 2), dtype=np.int64)  # 0 番は余分（前がないとき用）
dp[1, 1] = 1
for n in range(1, N + 1):
    i = np.arange(n + 1)[:, None]
    j = np.arange(n + 1)[None, :]
    k = n - i - j
    now = dp[1:n + 2, 1:n + 2] + dp[:n + 1, 1:n + 2] + dp[1:n + 2, :n + 1]
    x = i * A + j * C + k * E
    y = i * B + j * D + k * F
    near = (np.abs(x) <= BASE) & (np.abs(y) <= BASE) & (k >= 0)
    code = key(x[near], y[near])
    hit = walls[np.searchsorted(walls, code)] == code
    values = now[near]
    values[hit] = 0
    now[near] = values
    now[np.broadcast_to(k < 0, now.shape)] = 0
    dp[1:n + 2, 1:n + 2] = now % MOD
print(int(dp.sum() % MOD))
```

計算量：O(N³ log M)

## 間違えやすいところ

- 違う (i, j, k) でも、同じ場所になることがあります。障害物は場所で調べるので、問題ありません。

## 覚えておきたいこと

移動の種類が少ないときは、**それぞれの回数**を DP の状態にする。
