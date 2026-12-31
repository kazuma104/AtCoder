# ABC214 D - Sum of Maximum Weights

[問題ページ](https://atcoder.jp/contests/abc214/tasks/abc214_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：軽い辺から順につなぐ**

## 問題の要約

木の2頂点の組ごとに、間の道の「辺の重みの最大値」を考えます。全部の組についての合計を求めてください。

- N ≤ 10^5

## 考え方

辺を**重みの小さい順**に加えて、頂点をつないでいきます（Union-Find）。

重み w の辺で、大きさ a と b のかたまりがつながったとします。このとき初めてつながる組は `a × b` 個あります。その道の辺は、全部すでに加えられた辺なので、最大値はちょうど **w** です。

だから、`a × b × w` を足していけば答えになります。

## 小さい例で確認

入力
```text
3
1 2 10
2 3 20
```

出力
```text
50
```

10×1 + 20×2 = 50 です。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
edges = []
for _ in range(N - 1):
    u, v, w = map(int, input().split())
    edges.append((w, u, v))
edges.sort()

parent = list(range(N + 1))
size = [1] * (N + 1)


def find(v):
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    return v


ans = 0
for w, u, v in edges:
    u, v = find(u), find(v)
    ans += size[u] * size[v] * w
    if size[u] < size[v]:
        u, v = v, u
    parent[v] = u
    size[u] += size[v]
print(ans)
```

計算量：O(N log N)

## 間違えやすいところ

- 組を全部調べると、約50億通りになります。

## 覚えておきたいこと

「道の最大値」の合計は、**小さい辺から順につなぐ**。
