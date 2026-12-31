# ABC263 G - Erasing Prime Pairs

[問題ページ](https://atcoder.jp/contests/abc263/tasks/abc263_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1をできるだけ使わない最大流**

## 問題の要約

数 A_i が B_i 個ずつ書かれています。足して素数になる2個を選んで消すことを、最大で何回できますか。

- N ≤ 100、A_i ≤ 10^7、B_i ≤ 10^9

## 考え方

2つの数の和が素数になるのは、

- 和が奇数の素数 → **奇数と偶数**の組
- 和が 2 → **1 と 1** の組

です。1 + 1 がなければ、奇数を左、偶数を右に置いた**二部グラフのマッチング**で、**最大流**で解けます（始点 → 奇数、容量 B）。

### 1 の扱い

1 は、偶数と組にすることも、1 同士で組にすることもできます。偶数と組にすると1個で1回、1 同士だと2個で1回なので、偶数との組を優先するのが得です。ただし、**むだに 1 を使わない**ようにします。

1. 1 を使わずに（1 の容量を 0 にして）最大流を求める
2. 1 の容量を B にして、続きの流れを求める。増えた分が、必要な 1 の個数
3. 残った 1 を2個ずつ組にする

素数の判定は、`√(2×10^7)` = 約4500 までの素数で割って調べます。

## 小さい例で確認

入力
```text
3
1 5
2 2
4 1
```

出力
```text
4
```

1 と 2 で2回、1 と 4 で1回（和は 5）、残った 1 が2個で1回です。

## コード

```python
import sys
sys.setrecursionlimit(10**5)


class MaxFlow:  # Dinic 法
    def __init__(self, n):
        self.n = n
        self.graph = [[] for _ in range(n)]

    def add(self, u, v, cap):
        edge = [v, cap, len(self.graph[v])]
        self.graph[u].append(edge)
        self.graph[v].append([u, 0, len(self.graph[u]) - 1])
        return edge

    def dfs(self, v, t, f):
        if v == t:
            return f
        sent = 0
        while self.it[v] < len(self.graph[v]):
            edge = self.graph[v][self.it[v]]
            to, cap, rev = edge
            if cap > 0 and self.level[to] == self.level[v] + 1:
                d = self.dfs(to, t, min(f - sent, cap))
                if d > 0:
                    edge[1] -= d
                    self.graph[to][rev][1] += d
                    sent += d
                    if sent == f:
                        return sent
            self.it[v] += 1
        return sent

    def run(self, s, t):
        total = 0
        while True:
            self.level = [-1] * self.n
            self.level[s] = 0
            queue = [s]
            for v in queue:
                for to, cap, _ in self.graph[v]:
                    if cap > 0 and self.level[to] < 0:
                        self.level[to] = self.level[v] + 1
                        queue.append(to)
            if self.level[t] < 0:
                return total
            self.it = [0] * self.n
            total += self.dfs(s, t, 10**18)


primes = [p for p in range(2, 4500) if all(p % q for q in range(2, int(p**0.5) + 1))]


def is_prime(x):
    for p in primes:
        if p * p > x:
            return True
        if x % p == 0:
            return False
    return True


N = int(input())
numbers = [tuple(map(int, input().split())) for _ in range(N)]
flow = MaxFlow(N + 2)
s, t = N, N + 1
one_edge = None
one_count = 0
for i, (a, b) in enumerate(numbers):
    if a % 2 == 0:
        flow.add(i, t, b)
    elif a == 1:
        one_edge = flow.add(s, i, 0)  # 最初は使わない
        one_count = b
    else:
        flow.add(s, i, b)
for i, (a, _) in enumerate(numbers):
    for j, (c, _) in enumerate(numbers):
        if a % 2 == 1 and c % 2 == 0 and is_prime(a + c):
            flow.add(i, j, 10**12)
ans = flow.run(s, t)
if one_edge:
    one_edge[1] = one_count
    used = flow.run(s, t)  # 偶数との組に必要な 1 の個数
    ans += used + (one_count - used) // 2
print(ans)
```

計算量：最大流2回 + O(N² × √(最大値))

## 間違えやすいところ

- 最初から 1 を入れて最大流を求めると、ほかの奇数でもよい所に 1 を使ってしまうことがあります。

## 覚えておきたいこと

「なるべく使いたくないもの」は、**使わずに流してから、後で加えて続きを流す**。
