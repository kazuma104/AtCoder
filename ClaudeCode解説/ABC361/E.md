# ABC361 E - Tree and Hamilton Path 2

[問題ページ](https://atcoder.jp/contests/abc361/tasks/abc361_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部往復して、一番長い道だけ片道にする**

## 問題の要約

重みのついた木の、好きな頂点から始めて、全部の頂点を1度以上通ります。移動距離の最小を求めてください。

- N ≤ 2×10^5

## 考え方

始めの頂点にもどってくるなら、全部の辺を2回ずつ（行きと帰り）通るので、`2 × （辺の長さの合計）` です。

でも、もどらなくてよいので、始めから終わりまでの道の辺は、1回だけで済みます。その道は長いほど得なので、木で**一番長い道（直径）**を選びます。

```
答え = 2 × （合計） − （直径）
```

直径は、「適当な頂点から一番遠い頂点 a を見つけ、a から一番遠い頂点までの距離を求める」という2回の探索で分かります。

## 小さい例で確認

入力
```text
4
1 2 2
1 3 3
1 4 4
```

出力
```text
11
```

2 × 9 − 7 = 11 です。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
total = 0
for _ in range(N - 1):
    a, b, c = map(int, input().split())
    graph[a].append((b, c))
    graph[b].append((a, c))
    total += c


def farthest(s):
    dist = [-1] * (N + 1)
    dist[s] = 0
    stack = [s]
    while stack:
        v = stack.pop()
        for u, c in graph[v]:
            if dist[u] < 0:
                dist[u] = dist[v] + c
                stack.append(u)
    far = max(dist)
    return dist.index(far), far


a, _ = farthest(1)
_, diameter = farthest(a)
print(2 * total - diameter)
```

計算量：O(N)

## 間違えやすいところ

- 辺の本数ではなく、長さの合計が一番長い道を探します。

## 覚えておきたいこと

木を全部まわる距離は、**2 × 合計 − 直径**。
