# ABC215 G - Colorful Candies 2

[問題ページ](https://atcoder.jp/contests/abc215/tasks/abc215_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：個数が同じ色をまとめる**

## 問題の要約

N 個のキャンディから K 個をランダムに選びます。色の種類の数の期待値を、K = 1〜N のそれぞれについて求めてください（mod 998244353）。

- N ≤ 5×10^4

## 考え方

### 色ごとに考える

期待値は足し算できるので、「それぞれの色が1個以上選ばれる確率」を、全部の色について足します。

色が c 個あるとき、1個も選ばれない確率は `C(N−c, K) ÷ C(N, K)` です。だから、選ばれる確率は `1 − C(N−c, K) ÷ C(N, K)` です。

### 個数が同じ色をまとめる

色が N 種類あると、K ごとに N 回で遅くなります。でも、**個数 c が同じ色は確率も同じ**です。

個数の合計は N なので、c の種類は多くても約 √(2N) = 316 通りしかありません（1+2+3+… が N を超えないから）。だから、全部で 316 × N 回の計算で済みます。numpy でまとめて計算します。

計算には、階乗で書いた次の形を使います。

```
C(N−c, K) ÷ C(N, K) = (N−c)! × (N−K)! ÷ ((N−c−K)! × N!)
```

## 小さい例で確認

入力
```text
3
1 2 2
```

出力
```text
1
665496237
2
```

K = 2 は (1,2), (1,2), (2,2) で、期待値は 5/3 です。

## コード

```python
import numpy as np
from collections import Counter

N = int(input())
kinds = Counter(input().split())
same = Counter(kinds.values())  # 個数 → その個数の色が何種類あるか
MOD = 998244353

fact = [1] * (N + 1)
for i in range(1, N + 1):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * (N + 1)
inv[N] = pow(fact[N], MOD - 2, MOD)
for i in range(N, 0, -1):
    inv[i - 1] = inv[i] * i % MOD
F = np.array(fact, dtype=np.int64)
I = np.array(inv, dtype=np.int64)

ans = np.full(N + 1, len(kinds), dtype=np.int64)
for c, number in same.items():
    # K = 0 〜 N-c のとき、選ばれないことがある
    miss = F[N:c - 1:-1] if c > 0 else F[::-1]  # (N-K)!
    miss = miss * I[N - c::-1] % MOD  # ÷ (N-c-K)!
    miss = miss * (fact[N - c] * inv[N] % MOD * number % MOD) % MOD
    ans[:N - c + 1] -= miss
print("\n".join(map(str, (ans[1:] % MOD).tolist())))
```

計算量：O(N√N)

## 間違えやすいところ

- N−c 個より多く選ぶときは、その色が必ず選ばれます（確率1）。

## 覚えておきたいこと

合計が N の個数の**種類は約 √(2N) 通り**しかない。
