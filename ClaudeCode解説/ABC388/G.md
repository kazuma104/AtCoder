# ABC388 G - Simultaneous Kagamimochi 2

[問題ページ](https://atcoder.jp/contests/abc388/tasks/abc388_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：K 組作れる条件を、区間の最大の式に直す**

## 問題の要約

小さい順に並んだ N 個の餅があります。Q 個の質問 (L, R) に対して、L 番目から R 番目までの餅だけを使って、「上が下の半分以下」の組を同時に最大で何組作れるかを答えてください。

- N, Q ≤ 2×10^5

## 考え方

K 組作れる条件は、小さい方の K 個と、大きい方の K 個を順に組にできることです。

```
2 × A[L + i] ≤ A[R − K + 1 + i]    （i = 0, …, K−1）
```

`need[p]` = 「A[p] の2倍以上となる、最初の場所」とすると、これは `need[L + i] ≤ R − K + 1 + i` です。`p = L + i` と書き直すと、

```
need[p] − p ≤ R − K + 1 − L    （p = L, …, L + K − 1）
```

右側は p によらないので、`need[p] − p` の**区間の最大**だけを見ればよいです。区間の最大は、**スパーステーブル**（長さ 1, 2, 4, 8, … の区間の最大の表）ですぐに分かります。

K が大きいほど条件がきびしいので、K を**二分探索**します。

numpy で、全部の質問をまとめて二分探索します。

## 小さい例で確認

入力
```text
11
1 1 2 3 4 4 7 10 11 12 20
3
2 5
3 8
1 11
```

出力
```text
2
3
5
```

1つ目は 1, 2, 3, 4 で、(1, 3), (2, 4) の2組です。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N = int(data[0])
A = data[1:N + 1]
L, R = data[N + 2::2] - 1, data[N + 3::2] - 1
need = np.searchsorted(A, 2 * A) - np.arange(N)
table = [need]  # table[j][i] = i から 2^j 個の最大
while 2 << len(table) - 1 <= N:
    w = 1 << len(table) - 1
    table.append(np.maximum(table[-1][:-w], table[-1][w:]))
    table[-2] = np.concatenate((table[-2], np.zeros(N - len(table[-2]), dtype=np.int64)))
table[-1] = np.concatenate((table[-1], np.zeros(N - len(table[-1]), dtype=np.int64)))
table = np.array(table)
level = np.zeros(N + 1, dtype=np.int64)  # level[n] = 2^j <= n となる最大の j
for n in range(2, N + 1):
    level[n] = level[n // 2] + 1
low = np.zeros(len(L), dtype=np.int64)  # low 組は作れる
high = (R - L + 1) // 2 + 1  # high 組は作れない
while (high - low > 1).any():
    K = (low + high) // 2
    j = level[K]
    j = np.where(K > 0, j, 0)
    top = np.maximum(table[j, L], table[j, L + np.maximum(K, 1) - (1 << j)])
    ok = (K == 0) | (top <= R - K + 1 - L)
    low = np.where(ok, K, low)
    high = np.where(ok, high, K)
print("\n".join(map(str, low.tolist())))
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 上に使う餅と、下に使う餅が重ならないように、K は区間の長さの半分以下です。

## 覚えておきたいこと

「ずらした場所どうしの比較」は、**場所の差に直すと、区間の最大**になる。
