# ABC221 H - Count Multiset

[問題ページ](https://atcoder.jp/contests/abc221/tasks/abc221_h) ／ [コード](./H.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部から1を引く**

## 問題の要約

k 個の正の整数の組（順番は区別しない）で、合計が N、同じ数は M 個以下のものは何通りありますか。k = 1〜N について答えてください（998244353 で割った余り）。

- N ≤ 5000

## 考え方

`f[s][k]` = 合計が s、個数が k の組の数、とします。

k 個の**全部から 1 を引く**と、合計は `s − k` になります。このとき、もともと 1 だった数は 0 になって消えます。1 の個数を j（0 〜 M）とすると、残りは k − j 個の正の整数で、同じ数が M 個以下という条件はそのままです。

```
f[s][k] = f[s−k][k] + f[s−k][k−1] + ... + f[s−k][k−M]
```

これは f の横方向の**累積和** G を使えば、1つを O(1) で計算できます。

```
f[s][k] = G[s−k][k] − G[s−k][k−M−1]
```

表は 5000×5000 なので、numpy で s ごとに、全部の k をまとめて計算します。

## 小さい例で確認

入力
```text
4 1
```

出力
```text
1
1
0
0
```

{4} と {1,3} です。{2,2} は同じ数が2個なのでだめです。

## コード

```python
import numpy as np

N, M = map(int, input().split())
MOD = 998244353
# G[s][k+1] = f[s][0] + ... + f[s][k]（k = -1 のときは 0）
G = np.zeros((N + 1, N + 2), dtype=np.int32)
G[0, 1:] = 1
for s in range(1, N + 1):
    k = np.arange(1, s + 1)
    f = np.zeros(N + 2, dtype=np.int64)
    f[2:s + 2] = (G[s - k, k + 1].astype(np.int64) - G[s - k, np.maximum(k - M, 0)]) % MOD
    G[s] = np.cumsum(f) % MOD
answer = np.diff(G[N].astype(np.int64)) % MOD
print("\n".join(map(str, answer[1:].tolist())))
```

計算量：O(N²)

## 間違えやすいところ

- 「1 が何個あるか」を決めておくので、同じ組を二重に数えることはありません。

## 覚えておきたいこと

順番を区別しない分け方（分割数）は、**全部から 1 を引いて**小さい問題にする。
