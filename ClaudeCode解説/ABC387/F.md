# ABC387 F - Count Arrays

[問題ページ](https://atcoder.jp/contests/abc387/tasks/abc387_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：輪は同じ値、残りは木の DP**

## 問題の要約

数列 A があります。1〜M の整数の列 x で、全部の i について `x_i ≤ x_{A_i}` となるものは何個ですか（998244353 で割った余り）。

- N, M ≤ 2025

## 考え方

`i → A_i` という矢印を引くと、どの頂点からも矢印が1本ずつ出ます。進んでいくと、必ず**輪**に入ります。

輪の上では `x_a ≤ x_b ≤ … ≤ x_a` なので、**全部同じ値**です。輪を1つの頂点と考えると、残りは、輪を根とする木になります。

木の DP をします。

`dp[v][m]` = x_v = m のとき、v の下（v に向かってくる頂点たち）の決め方の数

子 c は m 以下ならよいので、

```
dp[v][m] = Π_{子 c} ( dp[c][1] + … + dp[c][m] )
```

累積和を取って掛けるだけです。輪は、輪の全部の頂点の子を、まとめて掛けます。

最後に、輪ごとの `Σ_m dp[輪][m]` を全部掛けます。

順番は、「矢印が入ってこない頂点」から順に処理すれば（トポロジカル順）、最後に輪だけが残ります。

## 小さい例で確認

入力
```text
4 3
2 1 1 4
```

出力
```text
18
```

{1, 2} が輪で、3 はその下、4 は1つだけの輪です。6 × 3 = 18 です。

## コード

```python
import numpy as np

MOD = 998244353
N, M = map(int, input().split())
A = [int(a) - 1 for a in input().split()]
incoming = [0] * N
for a in A:
    incoming[a] += 1
dp = np.ones((N, M), dtype=np.int64)
stack = [v for v in range(N) if incoming[v] == 0]
done = [False] * N
while stack:
    v = stack.pop()
    done[v] = True
    a = A[v]
    dp[a] = dp[a] * (np.cumsum(dp[v]) % MOD) % MOD
    incoming[a] -= 1
    if incoming[a] == 0:
        stack.append(a)
ans = 1
for v in range(N):
    if not done[v]:  # 輪の頂点
        total = np.ones(M, dtype=np.int64)
        while not done[v]:
            done[v] = True
            total = total * dp[v] % MOD
            v = A[v]
        ans = ans * (int(total.sum()) % MOD) % MOD
print(ans)
```

計算量：O(NM)

## 間違えやすいところ

- 自分を指す頂点（A_i = i）も、長さ 1 の輪です。

## 覚えておきたいこと

1つずつ矢印が出るグラフは、**輪と、それにつながる木**。輪をまとめれば、木の DP になる。
