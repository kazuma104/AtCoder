# ABC371 G - Lexicographically Smallest Permutation

[問題ページ](https://atcoder.jp/contests/abc371/tasks/abc371_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：前の輪で決まった回り方と、矛盾しない中で最小**

## 問題の要約

順列 P と A があります。「全部の i で同時に、A_i を A_{P_i} に変える」を好きな回数行うとき、できる A のうち、辞書順最小のものを求めてください。

- N ≤ 2×10^5

## 考え方

### 輪に分ける

`i → P_i` をたどると、いくつかの**輪**になります。長さ L の輪は、t 回の操作で t 個だけ回り、L 回で元にもどります。だから、輪の状態は「t を L で割った余り」で決まります。

### 前から順に決める

番号の小さい頂点から見て、まだ決まっていない輪に着いたら、その頂点の値が一番小さくなる回し方 s を選びます。ただし、t は全部の輪で共通なので、前に決めた輪と矛盾しない s だけを使えます。

### 矛盾しないか

2つの輪の条件 `t ≡ s (mod L)` と `t ≡ s' (mod L')` が両立するかは、素数のべきごとに調べれば分かります。

素数 p ごとに、「t を `p^k` で割った余りが r」という、今までで一番細かい条件 (p^k, r) を持っておきます。長さ L の輪を調べるときは、L の素因数 p ごとに、`p^a`（L に入っている分）と `p^k` の小さい方で割った余りが一致する s だけを候補にします。

L の素因数は6種類以下なので、輪ごとに O(6L) で、合計 O(N) です。t そのものは、とても大きい数になりますが、求める必要はありません。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5
2 1 4 5 3
2 1 5 3 4
```

出力
```text
1 2 3 4 5
```

長さ 2 の輪は1つ、長さ 3 の輪は1つ回します。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    P = [p - 1 for p in data[1:1 + N]]
    A = data[1 + N:]
    known = {}  # 素数 p -> (p^k, t を p^k で割った余り)
    done = [False] * N
    ans = [0] * N
    for i in range(N):
        if done[i]:
            continue
        cycle = []
        v = i
        while not done[v]:
            done[v] = True
            cycle.append(v)
            v = P[v]
        L = len(cycle)
        # L を素数のべきに分ける
        parts = []
        x, p = L, 2
        while p * p <= x:
            if x % p == 0:
                q = 1
                while x % p == 0:
                    x //= p
                    q *= p
                parts.append((p, q))
            p += 1
        if x > 1:
            parts.append((x, x))
        # 今までの条件に合う回し方の中で、最小の値を選ぶ
        conditions = []
        for p, q in parts:
            if p in known:
                k, r = known[p]
                m = min(k, q)
                conditions.append((m, r % m))
        best, shift = N + 1, 0
        for s in range(L):
            a = A[cycle[s]]
            if a < best:
                for m, r in conditions:
                    if s % m != r:
                        break
                else:
                    best, shift = a, s
        for p, q in parts:
            if p not in known or known[p][0] < q:
                known[p] = (q, shift % q)
        for j in range(L):
            ans[cycle[j]] = A[cycle[(j + shift) % L]]
    print(*ans)


main()
```

計算量：O(N × （素因数の種類）)

## 間違えやすいところ

- 輪ごとに、好きな回し方を選べるわけではありません。

## 覚えておきたいこと

「余りの条件」が両立するかは、**素数のべきごとに**、一番細かい条件とくらべる。
