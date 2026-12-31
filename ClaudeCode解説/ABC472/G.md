# ABC472 G - Cascading Grid

[問題ページ](https://atcoder.jp/contests/abc472/tasks/abc472_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：選んだら下も消える。最小カットで解く**

## 問題の要約

`+`, `-`, `#` のマス目があります。`#` でないマスを選び、そこから `#` を通らずに左・右・下へ動いて行けるマスを、全部 `#` に変えます。何回でも行えるとき、`（+ の個数） − （− の個数）` の最大を求めてください。

- H, W ≤ 30

## 考え方

### まとめる

横に続いた `#` でないマス（**横の列**）は、1つを消せば、全部消えます。だから、横の列を1つの頂点とします。

横の列 a のすぐ下に、別の横の列 b が接していれば、「a を消すなら、b も消す」という決まりがあります。

消す集まりは、この決まりを守っていれば、どんなものでも作れます。

### 最小カット

横の列ごとの得は、消すと `（− の個数） − （+ の個数）` だけ増えることです。「得のあるものは消したいが、下の損なものも消えてしまう」という選び方は、**最小カット**で解けます。

- 得 w > 0：出発点 → 頂点（容量 w）。消さないと w の損
- 得 w < 0：頂点 → 終点（容量 −w）。消すと −w の損
- a を消すなら b も消す：a → b（容量は無限）

損の合計の最小が、最小カット（= 最大流）です。

```
答え = （もとの値） + （得 w > 0 の合計） − （最大流）
```

最大流は 900 以下なので、流せる道を1本ずつ探すだけで間に合います。

## 小さい例で確認

入力
```text
2 2
-+
-+
```

出力
```text
0
```

どちらの行も得は 0 です。

## コード

```python
import sys


def main():
    data = sys.stdin.read().split()
    H, W = int(data[0]), int(data[1])
    S = data[2:]
    number = [[-1] * W for _ in range(H)]  # 横の列の番号
    gain = []
    for i in range(H):
        for j in range(W):
            if S[i][j] == "#":
                continue
            if j == 0 or S[i][j - 1] == "#":
                gain.append(0)
            number[i][j] = len(gain) - 1
            gain[-1] += 1 if S[i][j] == "-" else -1
    n = len(gain)
    s, t = n, n + 1
    INF = 10**9
    graph = [{} for _ in range(n + 2)]  # graph[a][b] = 残りの容量
    for v, w in enumerate(gain):
        if w > 0:
            graph[s][v] = w
            graph[v][s] = 0
        elif w < 0:
            graph[v][t] = -w
            graph[t][v] = 0
    for i in range(H - 1):
        for j in range(W):
            a, b = number[i][j], number[i + 1][j]
            if a >= 0 and b >= 0:
                graph[a][b] = INF
                graph[b].setdefault(a, 0)
    flow = 0
    while True:
        before = {s: -1}
        queue = [s]
        for v in queue:
            for u, c in graph[v].items():
                if c > 0 and u not in before:
                    before[u] = v
                    queue.append(u)
            if t in before:
                break
        if t not in before:
            break
        path = []
        v = t
        while v != s:
            path.append((before[v], v))
            v = before[v]
        f = min(graph[a][b] for a, b in path)
        for a, b in path:
            graph[a][b] -= f
            graph[b][a] += f
        flow += f
    print(-sum(gain) + sum(w for w in gain if w > 0) - flow)


main()
```

計算量：O(流量 × 辺の数)

## 間違えやすいところ

- 上の横の列から下へ行けても、下から上へは行けません。向きのある辺です。

## 覚えておきたいこと

「これを選ぶなら、あれも選ぶ」という決まりのある最大化は、**最小カット**。
