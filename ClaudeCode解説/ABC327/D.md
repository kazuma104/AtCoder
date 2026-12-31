# ABC327 D - Good Tuple Problem

[問題ページ](https://atcoder.jp/contests/abc327/tasks/abc327_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：2色で塗り分けられるか**

## 問題の要約

長さ M の列 A, B があります。1〜N のそれぞれに 0 か 1 を決めて、全部の i で「A_i と B_i の値が違う」ようにできるか判定してください。

- N, M ≤ 2×10^5

## 考え方

1〜N を頂点、(A_i, B_i) を辺とするグラフを考えます。条件は、「辺の両端が違う色になるように、2色で塗り分けられるか」、つまり**二部グラフ**かどうかです。

まだ塗っていない頂点を1つ 0 で塗り、つながっている頂点を順に反対の色で塗っていきます。もう塗られている隣が同じ色なら、塗り分けはできません。

グラフはつながっていないことがあるので、全部の頂点から始めてみます。

## 小さい例で確認

入力
```text
3 2
1 2
2 3
```

出力
```text
Yes
```

0, 1, 0 と決めればよいです。

## コード

```python
def main():
    N, M = map(int, input().split())
    A = list(map(int, input().split()))
    B = list(map(int, input().split()))
    graph = [[] for _ in range(N + 1)]
    for a, b in zip(A, B):
        graph[a].append(b)
        graph[b].append(a)
    color = [-1] * (N + 1)
    for s in range(1, N + 1):
        if color[s] >= 0:
            continue
        color[s] = 0
        stack = [s]
        while stack:
            v = stack.pop()
            for u in graph[v]:
                if color[u] < 0:
                    color[u] = 1 - color[v]
                    stack.append(u)
                elif color[u] == color[v]:
                    print("No")
                    return
    print("Yes")


main()
```

計算量：O(N + M)

## 間違えやすいところ

- `A_i = B_i` のときは、必ず No です（自分と同じ色になる）。

## 覚えておきたいこと

「違う値にする」条件は、**二部グラフの判定**。
