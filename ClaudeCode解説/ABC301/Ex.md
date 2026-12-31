# ABC301 Ex - Difference of Distance

[問題ページ](https://atcoder.jp/contests/abc301/tasks/abc301_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：同じ重さの辺だけで、橋になっているか**

## 問題の要約

重み付きのグラフで、d(s, t) を「s から t への道の、辺の重みの最大値」の最小値とします。「辺 A の重みを1増やすと、d(S, T) はいくつ変わるか」という質問に Q 個答えてください（それぞれ独立）。

- N, M, Q ≤ 2×10^5

## 考え方

重みは1しか増えないので、答えは 0 か 1 です。

### 1 になる条件

辺 A の重みを w とします。答えが 1 になるのは、次の両方を満たすときです。

1. もともと `d(S, T) = w`。つまり、w より小さい辺だけでは S と T がつながらず、w 以下の辺を使うとつながる
2. 辺 A を取り除くと、w 以下の辺で S と T がつながらなくなる

### 重さごとに調べる

重さ w の小さい順に、次のことをします。

- w より小さい辺で、つながっている頂点を **UnionFind** でまとめておく
- まとめたかたまりを頂点として、重さがちょうど w の辺だけのグラフを作る

このグラフで、辺 A が**橋**（取り除くとグラフが分かれる辺）で、しかも S と T を**分ける**なら、答えは 1 です。

橋は、深さ優先探索で見つけられます。橋の下側の部分木に、S と T の**片方だけ**が入っていれば、分けていることになります。部分木に入っているかは、訪れた順の番号の範囲で分かります。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4 4
1 2 1
2 3 2
3 4 2
2 4 2
2
1 1 2
2 1 3
```

出力
```text
1
0
```

1つ目は、辺1を通るしかありません。2つ目は、2 → 4 → 3 があります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    U, V, W = data[2:2 + 3 * M:3], data[3:2 + 3 * M:3], data[4:2 + 3 * M:3]
    pos = 2 + 3 * M
    Q = data[pos]
    edges = [[] for _ in range(M + 1)]  # 重さごとの辺
    for i in range(M):
        edges[W[i]].append(i)
    ask = [[] for _ in range(M + 1)]
    for q in range(Q):
        a, s, t = data[pos + 1 + 3 * q:pos + 4 + 3 * q]
        ask[W[a - 1]].append((q, a - 1, s, t))
    parent = list(range(N + 1))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    ans = [0] * Q
    for w in range(1, M + 1):
        if ask[w]:
            graph = {}
            for i in edges[w]:
                a, b = find(U[i]), find(V[i])
                if a != b:
                    graph.setdefault(a, []).append((b, i))
                    graph.setdefault(b, []).append((a, i))
            number, low, last, tree = {}, {}, {}, {}
            lower = {}  # 辺 → 下側の頂点
            for r in graph:
                if r in number:
                    continue
                number[r] = low[r] = len(number)
                tree[r] = r  # どの連結成分か
                stack = [(r, -1, iter(graph[r]))]
                while stack:
                    v, e, it = stack[-1]
                    for u, i in it:
                        if i == e:
                            continue
                        if u in number:
                            if number[u] < low[v]:
                                low[v] = number[u]
                        else:
                            number[u] = low[u] = len(number)
                            tree[u] = r
                            lower[i] = u
                            stack.append((u, i, iter(graph[u])))
                            break
                    else:
                        stack.pop()
                        last[v] = len(number)
                        if stack:
                            p = stack[-1][0]
                            if low[v] < low[p]:
                                low[p] = low[v]
            for q, i, s, t in ask[w]:
                if i not in lower:
                    continue
                c = lower[i]
                if low[c] != number[c]:  # 橋ではない
                    continue
                s, t = find(s), find(t)
                if s not in number or t not in number or tree[s] != tree[t]:
                    continue
                inside_s = number[c] <= number[s] < last[c]
                inside_t = number[c] <= number[t] < last[c]
                if inside_s != inside_t:
                    ans[q] = 1
        for i in edges[w]:
            parent[find(U[i])] = find(V[i])
    print("\n".join(map(str, ans)))


main()
```

計算量：O((N + M + Q) log N)

## 間違えやすいところ

- 同じ2点を結ぶ辺が何本もあるときは、どれも橋ではありません。「来た辺」は、頂点ではなく辺の番号で見分けます。

## 覚えておきたいこと

「この辺がないと困るか」は、**橋かどうか**で判定する。重さごとに、小さい辺をまとめてから考える。
