# ABC400 F - Happy Birthday! 3

[問題ページ](https://atcoder.jp/contests/abc400/tasks/abc400_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：同じ色でつながる操作をまとめる、区間の DP**

## 問題の要約

円形に並んだ N 個のピースを、目的の色 C_i に塗ります。連続する b 個を色 c に塗るコストは `b + X_c` です（何回重ねて塗ってもよい）。最小のコストを求めてください。

- N ≤ 400

## 考え方

円を切って、2周分並べた列の、長さ N の区間を考えます。どこで切るかを全部試し、最小を取ります。

### 2つの DP

`f[l, r)` = 区間 [l, r) を、正しく塗る最小のコスト

`g[l, r)` = l と r − 1 が、**同じ1回の操作**（色 C_l、[l, r) の全部をおおう）で塗られているときの、最小のコスト（X は含めない）

g は、その操作の色がそのまま見えている、最後の場所を1つずつのばしていきます。前の場所を m − 1 とすると、間の [m, r − 1) は、後から上に塗るので f のコストがかかり、さらに、下の操作もその分だけ長くなります。

```
g[l, r) = min_m ( g[l, m) + f[m, r−1) + (r − 1 − m) + 1 )    （C_l = C_{r−1} のとき）
f[l, r) = min_m ( g[l, m) + X_{C_l} + f[m, r) )
```

### 速くする

区間の長さと、分ける場所ごとに、始まり l についてまとめて numpy で計算します。

## 小さい例で確認

入力
```text
6
1 4 2 1 2 5
1 2 3 4 5 6
```

出力
```text
20
```

色 1 で長く塗った上に、色 2 と色 4 を塗り重ねるなど、まとめて塗る所を作ります。

## コード

```python
import numpy as np

N = int(input())
C = np.array(input().split(), dtype=np.int64) - 1
X = np.array(input().split(), dtype=np.int64)
C = np.concatenate((C, C))  # 2 周分
cost = X[C]
INF = 1 << 60
# F[n][l] = f[l, l+n)、G[n][l] = g[l, l+n)
F = np.full((N + 1, 2 * N), INF, dtype=np.int64)
G = np.full((N + 1, 2 * N), INF, dtype=np.int64)
F[0] = 0
G[1] = 1
F[1] = 1 + cost
for n in range(2, N + 1):
    L = 2 * N - n + 1  # 始まりの個数
    best = np.full(L, INF, dtype=np.int64)
    for k in range(1, n):  # m = l + k
        value = G[k, :L] + F[n - 1 - k, k:k + L]
        value += n - k
        np.minimum(best, value, out=best)
    same = C[:L] == C[n - 1:n - 1 + L]
    G[n, :L] = np.where(same, np.minimum(best, INF), INF)
    best = G[n, :L].copy()
    for k in range(1, n):
        np.minimum(best, G[k, :L] + F[n - k, k:k + L], out=best)
    F[n, :L] = np.minimum(best + cost[:L], INF)
print(F[N, :N].min())
```

計算量：O(N³)

## 間違えやすいところ

- 円なので、切る場所を全部試します。
- 無限大同士を足しても、64 ビットの整数があふれない大きさにします。

## 覚えておきたいこと

「重ね塗り」は、**同じ操作で見えている場所を、順につなぐ区間の DP**。
