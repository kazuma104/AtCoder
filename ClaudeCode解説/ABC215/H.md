# ABC215 H - Cabbage Master

[問題ページ](https://atcoder.jp/contests/abc215/tasks/abc215_h) ／ [コード](./H.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ホールの定理**

## 問題の要約

N 種類のキャベツが A_i 個ずつあり、M 社が B_j 個ずつ注文しています。会社ごとに受け取れる種類が決まっています。どう出荷しても足りない会社が出るように、キャベツを食べます。最小の個数と、食べ方の数（998244353 で割った余り）を求めてください。

- N ≤ 20、M ≤ 10^4

## 考え方

### 足りなくなる条件（ホールの定理）

キャベツの種類の集合 S を考えます。「S の種類**しか受け取れない**会社」の注文の合計を `need[S]` とします。

全部の会社に出荷できる ⇔ どの S についても、`S のキャベツの合計 ≥ need[S]`

だから、どれか1つの S（need[S] > 0）で、`合計 − need[S]` より1個多く食べれば、足りなくなります。

```
X = min( A の合計[S] − need[S] ) + 1
```

X が 0 以下なら、もともと足りないので、食べる個数は 0（1通り）です。

### 食べ方の数

X 個食べて足りなくなるのは、最小になる S（**ぎりぎりの S**）があって、食べた X 個が**全部 S の種類**のときです。

食べた種類の集合をちょうど U とすると、「U を含むぎりぎりの S がある」なら成功です。

- `C(合計[U], X)`：U の種類だけから X 個選ぶ方法（使わない種類があってもよい）
- 「ちょうど U の種類を全部使う」方法は、ここから、小さい集合の分を引いて求める（包除原理）

最後に、成功する U について足します。

### 計算

集合は `2^20` 個あります。「含む集合・含まれる集合についての合計」は、1種類ずつ順に計算できます（高速ゼータ変換）。numpy でまとめて計算します。

## 小さい例で確認

入力
```text
1 1
3
2
1
```

出力
```text
2 3
```

3個のうち2個食べると、1個しか残らず足りません。C(3,2) = 3 通りです。

## コード

```python
import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M = int(data[0]), int(data[1])
A = data[2:2 + N]
B = data[2 + N:2 + N + M]
C = data[2 + N + M:].reshape(N, M)
MOD = 998244353
FULL = 1 << N


def cumulative_product(a):
    # 累積の積（正方形に並べて計算）
    size = int(len(a)**0.5) + 1
    b = np.ones(size * size, dtype=np.int64)
    b[:len(a)] = a
    b = b.reshape(size, size)
    for i in range(1, size):
        b[:, i] = b[:, i] * b[:, i - 1] % MOD
    for i in range(1, size):
        b[i] = b[i] * b[i - 1, -1] % MOD
    return b.reshape(-1)[:len(a)]


masks = (C << np.arange(N)[:, None]).sum(axis=0)  # 会社ごとの、受け取れる種類
need = np.bincount(masks, weights=B, minlength=FULL).astype(np.int64)
total = np.zeros(FULL, dtype=np.int64)
for i in range(N):
    shape = (-1, 2, 1 << i)
    need.reshape(shape)[:, 1] += need.reshape(shape)[:, 0]  # 含まれる集合の合計
    total.reshape(shape)[:, 1] += A[i]

INF = 10**15
spare = np.where(need > 0, total - need, INF)
least = int(spare.min())
X = least + 1
if X <= 0:
    print(0, 1)
else:
    ok = spare == least  # ぎりぎりの集合
    top = int(total[-1])
    n = np.arange(top + 1, dtype=np.int64)
    fact = cumulative_product(np.maximum(n, 1))
    last = pow(int(fact[-1]), MOD - 2, MOD)
    down = n[::-1].copy()
    first = np.concatenate([[last], down[:-1]])
    inverse = cumulative_product(first)[::-1]  # 階乗の逆数

    # C(total, X)
    rest = np.maximum(total - X, 0)
    ways = fact[total] * inverse[rest] % MOD * int(inverse[X]) % MOD
    ways[total < X] = 0
    for i in range(N):
        shape = (-1, 2, 1 << i)
        w = ways.reshape(shape)
        w[:, 1] = (w[:, 1] - w[:, 0]) % MOD  # ちょうどその種類を全部使う
        o = ok.reshape(shape)
        o[:, 0] |= o[:, 1]  # 含む集合に、ぎりぎりのものがあるか
    print(X, int(ways[ok].sum() % MOD))
```

計算量：O(2^N × N + M × N + A の合計)

## 間違えやすいところ

- 注文のない S（need[S] = 0）は、キャベツが 0 個でも足りるので、対象にしません。

## 覚えておきたいこと

「全員に割り当てられるか」は**ホールの定理**：どの集まりでも、使えるものが足りるか。
