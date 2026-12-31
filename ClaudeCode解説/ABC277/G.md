# ABC277 G - Random Walk to Millionaire

[問題ページ](https://atcoder.jp/contests/abc277/tasks/abc277_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：人数・合計・2乗の合計だけを持つ**

## 問題の要約

グラフの頂点 1 から、隣の頂点へ同じ確率で K 回移動します。`C_v = 0` の頂点に着くとレベルが1上がり、`C_v = 1` の頂点に着くと、レベル X のとき X² 円もらえます。もらえる金額の期待値を求めてください（mod 998244353）。

- N, M, K ≤ 3000

## 考え方

「今いる頂点とレベル」を状態にすると、`3000 × 3000` 個の状態を 3000 回更新することになり、多すぎます。

知りたいのは X² の期待値だけです。そこで、頂点ごとに次の3つだけを持ちます。

- p：そこにいる確率
- s：（確率 × X）の合計
- q：（確率 × X²）の合計

レベルが1上がると、`(X + 1)² = X² + 2X + 1` なので、

```
q ← q + 2s + p
s ← s + p
```

と、3つだけで計算できます。お金をもらう頂点では、q を答えに足します。

移動は、`値 ÷ 次数` を隣に配ればよいです。1回の移動で辺は `2M` 本なので、全体で `K × M` くらいです。numpy でまとめて計算します。

## 小さい例で確認

入力
```text
2 1 4
1 2
0 1
```

出力
```text
1
```

2（レベル0で0円）→ 1（レベル1）→ 2（1円）→ 1 です。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M, K = data[:3].tolist()
MOD = 998244353
edges = data[3:3 + 2 * M].reshape(M, 2) - 1
C = data[3 + 2 * M:]
start = np.concatenate([edges[:, 0], edges[:, 1]])
goal = np.concatenate([edges[:, 1], edges[:, 0]])
order = np.argsort(goal, kind="stable")  # 行き先の順に並べる
start, goal = start[order], goal[order]
degree = np.bincount(goal, minlength=N)
first = np.concatenate([[0], np.cumsum(degree)[:-1]])
inv = np.array([pow(d, MOD - 2, MOD) for d in degree.tolist()], dtype=np.int64)

up = C == 0
state = np.zeros((3, N), dtype=np.int64)  # p, s, q
state[0, 0] = 1
ans = 0
for _ in range(K):
    share = state * inv % MOD
    # 行き先ごとに合計する
    state = np.add.reduceat(share[:, start], first, axis=1) % MOD
    ans += int(state[2, ~up].sum())
    p, s, q = state[:, up]
    state[2, up] = (q + 2 * s + p) % MOD
    state[1, up] = (s + p) % MOD
print(ans % MOD)
```

計算量：O(K(N + M))

## 間違えやすいところ

- 最初の頂点 1 では、何も起きません（移動した後だけ）。

## 覚えておきたいこと

X² の期待値は、**確率、X、X² の3つの合計**があれば更新できる。
