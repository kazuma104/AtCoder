# ABC280 F - Pay or Receive

[問題ページ](https://atcoder.jp/contests/abc280/tasks/abc280_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：街に高さを付ける**

## 問題の要約

N 個の街と M 本の道路があります。道路を A → B に進むとポイントが C 増え、B → A に進むと C 減ります。Q 個の質問 (X, Y) に、X から始めて Y にいるときの最大のポイントを答えてください（行けなければ nan、いくらでも増やせるなら inf）。

- N, M, Q ≤ 10^5

## 考え方

街に「高さ」を付けて、`高さ[B] = 高さ[A] + C` となるようにできたとします。すると、どの道を通っても、増えるポイントは**高さの差** `高さ[Y] − 高さ[X]` で、いつも同じです。

### つじつまが合わないとき

探索で高さを付けていくと、すでに高さのある街に、違う高さが付こうとすることがあります。それは、1周するとポイントが変わる輪があるということです。輪を**増える向きに**何度も回れば、いくらでも増やせます。

だから、つながっている部分（連結成分）ごとに探索し、つじつまの合わない道路が1本でもあれば、その成分の答えは全部 inf です。

- 違う成分 → nan
- つじつまが合わない成分 → inf
- それ以外 → 高さの差

## 小さい例で確認

入力
```text
3 2 3
1 2 5
2 2 1
1 2
3 3
1 3
```

出力
```text
inf
0
nan
```

街2の道路を回ると、いくらでも増やせます。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, Q = data[:3]
    graph = [[] for _ in range(N + 1)]
    pos = 3
    for _ in range(M):
        a, b, c = data[pos:pos + 3]
        pos += 3
        graph[a].append((b, c))
        graph[b].append((a, -c))
    group = [0] * (N + 1)
    height = [0] * (N + 1)
    infinite = [False] * (N + 1)
    for s in range(1, N + 1):
        if group[s]:
            continue
        group[s] = s
        stack = [s]
        while stack:
            v = stack.pop()
            for u, c in graph[v]:
                if group[u] == 0:
                    group[u] = s
                    height[u] = height[v] + c
                    stack.append(u)
                elif height[u] != height[v] + c:
                    infinite[s] = True
    out = []
    for _ in range(Q):
        x, y = data[pos], data[pos + 1]
        pos += 2
        if group[x] != group[y]:
            out.append("nan")
        elif infinite[group[x]]:
            out.append("inf")
        else:
            out.append(str(height[y] - height[x]))
    print("\n".join(out))


main()
```

計算量：O(N + M + Q)

## 間違えやすいところ

- 同じ街をつなぐ道路（A = B）もあります。

## 覚えておきたいこと

行きと帰りで符号が逆の重みなら、**頂点に高さを付けて**差で考える。
