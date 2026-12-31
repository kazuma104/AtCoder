# ABC397 G - Maximize Distance

[問題ページ](https://atcoder.jp/contests/abc397/tasks/abc397_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：距離を d にするのに必要な辺の数は、最小カット**

## 問題の要約

有向グラフの M 本の辺から、ちょうど K 本の重みを 1 にします（残りは 0）。頂点 1 から N への最短距離の最大を求めてください。

- N ≤ 30、K ≤ M ≤ 100

## 考え方

### 逆に考える

「最短距離を d 以上にするのに、最低何本必要か」が分かれば、それが K 以下となる最大の d が答えです（余った分は、どの辺を 1 にしても距離は短くなりません）。

### 頂点に高さを付ける

頂点 v に高さ `p_v`（0〜d）を付け、`p_1 = 0`、`p_N = d` とします。辺 u → v について、

- `p_v ≤ p_u`：重み 0 でよい
- `p_v = p_u + 1`：重み 1 が必要
- `p_v ≥ p_u + 2`：だめ（重みは 1 までなので）

高さを、1 からの最短距離と考えれば、「d 以上にできる」ことと、このような高さが付けられることは同じです。重み 1 の辺の本数を最小にします。

### 最小カット

頂点を d 個に増やし、`(v, k)` が「p_v ≥ k」（k = 1〜d）を表すことにします。辺 u → v ごとに、

- `p_v ≥ k` なのに `p_u < k` なら、コスト 1（k ごとに 1 本）
- `p_v ≥ k + 1` なのに `p_u < k` は、だめ（無限大）

これは**最小カット**で求められます。流れの量が K をこえたら、そこでやめます。

d は 1 から順に増やし、K をこえたら終わりです。

## 小さい例で確認

入力
```text
3 3 2
1 2
2 3
1 3
```

出力
```text
1
```

距離を 2 にするには、3本とも必要です。

## コード

```python
import sys
sys.setrecursionlimit(10**5)


def main():
    N, M, K = map(int, input().split())
    edges = [tuple(map(int, input().split())) for _ in range(M)]
    INF = 1 << 30

    def possible(d):  # K 本以下で、距離を d 以上にできるか
        # 頂点 v の高さ k は番号 v*(d+1)+k。始点側 = 「p_v >= k」
        # k = 0 は必ず始点側、k = d+1 は必ず終点側
        s, g = 0, 1

        def node(v, k):
            if k <= 0:
                return s
            if k > d:
                return g
            if v == N:
                return s  # p_N = d
            if v == 1:
                return g  # p_1 = 0
            return 2 + v * d + k - 1

        n = 2 + (N + 1) * d
        graph = [[] for _ in range(n)]
        to, cap = [], []

        def add(u, v, c):
            if u == v or u == g or v == s:
                return
            graph[u].append(len(to))
            to.append(v)
            cap.append(c)
            graph[v].append(len(to))
            to.append(u)
            cap.append(0)

        for v in range(2, N):
            for k in range(2, d + 1):
                add(node(v, k), node(v, k - 1), INF)  # p_v >= k なら p_v >= k-1
        for u, v in edges:
            for k in range(1, d + 1):
                add(node(v, k), node(u, k), 1)
                add(node(v, k + 1), node(u, k), INF)

        flow = 0
        while flow <= K:
            before = [-1] * n  # どの辺で来たか
            before[s] = -2
            queue = [s]
            for v in queue:
                if v == g:
                    break
                for e in graph[v]:
                    u = to[e]
                    if cap[e] and before[u] == -1:
                        before[u] = e
                        queue.append(u)
            if before[g] == -1:
                return True
            path = []
            v = g
            while v != s:
                path.append(before[v])
                v = to[before[v] ^ 1]
            f = min(cap[e] for e in path)
            for e in path:
                cap[e] -= f
                cap[e ^ 1] += f
            flow += f
        return False

    d = 0
    while d + 1 < N and possible(d + 1):
        d += 1
    print(d)


main()
```

計算量：O(N × K × N(N + M))

## 間違えやすいところ

- 辺の重みは 1 までなので、「高さの差が 2 以上」を無限大の辺で禁止します。

## 覚えておきたいこと

「最短距離を大きくする」は、**頂点に高さを付けて、高さが上がる辺を数える**最小カット。
