# ABC231 H - Minimum Coloring

[問題ページ](https://atcoder.jp/contests/abc231/tasks/abc231_h) ／ [コード](./H.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最小の辺カバーをマッチングに直す**

## 問題の要約

H×W のマスに白い駒が N 個あり、駒 i を黒くするには C_i かかります。どの行と列にも黒い駒があるようにする、最小のコストを求めてください。

- H, W, N ≤ 1000

## 考え方

行と列を頂点、駒を「行と列を結ぶ辺」と考えます。すると、「全部の頂点に触れるように辺を選ぶ」（**辺カバー**）という問題になります。

### マッチングに直す

まず、それぞれの頂点が、自分に付いている**一番安い辺**を勝手に選んだとします。コストは `Σ m_v`（m_v = 頂点 v の一番安い辺）です。

次に、行 a と列 b が、1本の辺（コスト c）を**2人で共有**すると、`m_a + m_b − c` だけ得をします。共有する辺は、同じ頂点に2本付けても意味がないので、**マッチング**（端点を共有しない辺の集まり）になります。

```
答え = Σ m_v − (得の合計の最大)
```

### 最大の得

得の合計が最大のマッチングは、**費用流**で求めます。1本ずつ、得が一番大きくなる道を探して流し、得がなくなったら終わります。道を探すにはダイクストラ法とポテンシャルを使います。

計算が多いので、**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2 3 6
1 1 1
1 2 10
1 3 100
2 1 1000
2 2 10000
2 3 100000
```

出力
```text
1110
```

1000（2行目と1列目）、10、100 の駒を選びます。

## コード

```python
import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.read().split()))
    H, W, N = data[:3]
    INF = 10**18
    pieces = [(data[i] - 1, H + data[i + 1] - 1, data[i + 2]) for i in range(3, 3 + 3 * N, 3)]
    V = H + W
    cheap = [INF] * V  # 一番安い辺
    for a, b, c in pieces:
        cheap[a] = min(cheap[a], c)
        cheap[b] = min(cheap[b], c)

    # 辺 e の費用は c - m_a - m_b（マイナスなら得）
    graph = [[] for _ in range(H)]
    potential = [0] * V
    for a, b, c in pieces:
        cost = c - cheap[a] - cheap[b]
        graph[a].append((b, cost))
        potential[b] = min(potential[b], cost)
    partner = [-1] * V
    paid = [0] * V  # 列 b と組んでいる辺の費用

    ans = sum(cheap)
    while True:
        dist = [INF] * V
        before = [-1] * V
        via = [0] * V  # 使った辺の費用
        heap = []
        for a in range(H):
            if partner[a] < 0:
                dist[a] = -potential[a]
                heappush(heap, (dist[a], a))
        while heap:
            d, v = heappop(heap)
            if d > dist[v]:
                continue
            base = d + potential[v]
            if v < H:
                for b, cost in graph[v]:
                    if partner[v] != b:
                        new = base + cost - potential[b]
                        if new < dist[b]:
                            dist[b] = new
                            before[b] = v
                            via[b] = cost
                            heappush(heap, (new, b))
            elif partner[v] >= 0:  # 組をやめて、行に戻る
                a = partner[v]
                new = base - paid[v] - potential[a]
                if new < dist[a]:
                    dist[a] = new
                    before[a] = v
                    heappush(heap, (new, a))
        goal = -1
        best = 0
        for v in range(V):
            if dist[v] < INF:
                potential[v] += dist[v]
                if v >= H and partner[v] < 0 and potential[v] < best:
                    best = potential[v]
                    goal = v
        if goal < 0:  # もう得をしない
            break
        ans += best
        b = goal
        while b >= 0:  # 道に沿って組み直す
            a = before[b]
            next_b = before[a]
            partner[a] = b
            partner[b] = a
            paid[b] = via[b]
            b = next_b
    print(ans)


main()
```

計算量：O((H + W) × N log N)

## 間違えやすいところ

- 「得」がマイナスになる辺は、共有しない方がよいので使いません。

## 覚えておきたいこと

「全部の頂点に触れる」最小コストは、**各自の最安の合計 − 共有で得する分（マッチング）**。
