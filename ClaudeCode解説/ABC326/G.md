# ABC326 G - Unlock Achievement

[問題ページ](https://atcoder.jp/contests/abc326/tasks/abc326_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：「あきらめる報酬」と「払うコスト」の最小カット**

## 問題の要約

N 種類のスキル（最初はレベル1）を、1レベルにつき C_i 円で上げられます。M 種類のアチーブメントは、全部のスキルが決まったレベル以上なら、A_i 円もらえます。`報酬 − コスト` の最大値を求めてください。

- N, M ≤ 50、レベルは 5 まで

## 考え方

### 損を最小にする

全部の報酬をもらったとして、そこから「もらえなかった報酬」と「払ったコスト」を引くと考えます。この2つの合計（損）を最小にします。

### 最小カット

次のグラフで、始点から終点へ行けないように辺を切るときの、最小の費用を求めます。

- 始点 → アチーブメント i：容量 A_i（切る = 報酬をあきらめる）
- アチーブメント i → 「スキル j をレベル L 以上にする」：容量は無限（切れない）
- 「スキル j をレベル k 以上」→「スキル j をレベル k − 1 以上」：容量は無限
- 「スキル j をレベル k 以上」→ 終点：容量 C_j（切る = 1レベル分のコストを払う）

アチーブメントをあきらめないなら、必要なレベルの分のコストを、全部払わなければなりません。

**最小カットは最大流と同じ**なので、最大流のアルゴリズム（ディニッツ法）で求めます。答えは、`報酬の合計 − 最大流` です。

## 小さい例で確認

入力
```text
2 2
10 20
100 50
3 1
1 5
```

出力
```text
80
```

スキル1を2つ上げて 20 円、報酬は 100 円です。

## コード

```python
import sys


class MaxFlow:
    def __init__(self, n):
        self.graph = [[] for _ in range(n)]

    def add_edge(self, u, v, c):
        self.graph[u].append([v, c, len(self.graph[v])])
        self.graph[v].append([u, 0, len(self.graph[u]) - 1])

    def flow(self, s, t):
        total = 0
        while True:
            level = [-1] * len(self.graph)
            level[s] = 0
            queue = [s]
            for v in queue:
                for u, c, _ in self.graph[v]:
                    if c > 0 and level[u] < 0:
                        level[u] = level[v] + 1
                        queue.append(u)
            if level[t] < 0:
                return total
            index = [0] * len(self.graph)

            def push(v, limit):
                if v == t:
                    return limit
                sent = 0
                while index[v] < len(self.graph[v]):
                    e = self.graph[v][index[v]]
                    u, c, back = e
                    if c > 0 and level[u] == level[v] + 1:
                        f = push(u, min(c, limit - sent))
                        e[1] -= f
                        self.graph[u][back][1] += f
                        sent += f
                        if sent == limit:
                            return sent
                    index[v] += 1
                return sent

            total += push(s, 10**18)


def main():
    data = list(map(int, sys.stdin.read().split()))
    N, M = data[0], data[1]
    C = data[2:2 + N]
    A = data[2 + N:2 + N + M]
    L = data[2 + N + M:]
    s, t = 0, 1
    INF = 10**15
    network = MaxFlow(2 + M + 4 * N)

    def skill(j, k):  # スキル j をレベル k 以上にする（k = 2〜5）
        return 2 + M + 4 * j + k - 2

    for j in range(N):
        for k in range(2, 6):
            network.add_edge(skill(j, k), t, C[j])
            if k > 2:
                network.add_edge(skill(j, k), skill(j, k - 1), INF)
    for i in range(M):
        network.add_edge(s, 2 + i, A[i])
        for j in range(N):
            if L[i * N + j] > 1:
                network.add_edge(2 + i, skill(j, L[i * N + j]), INF)
    print(sum(A) - network.flow(s, t))


main()
```

計算量：ディニッツ法（頂点が約 250、辺が約 2700）

## 間違えやすいところ

- 最初からレベル1なので、レベル1の条件は辺を張る必要がありません。

## 覚えておきたいこと

「得をあきらめるか、費用を払うか」の問題は、**最小カット**で解ける。
