# ABC267 F - Exactly K Steps

[問題ページ](https://atcoder.jp/contests/abc267/tasks/abc267_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：一番遠い頂点は直径の端**

## 問題の要約

木があり、「頂点 U からの距離がちょうど K の頂点を1つ答える（なければ −1）」という質問に Q 回答えてください。

- N, Q ≤ 2×10^5

## 考え方

### どこまで行けるか

木の**直径**（一番長い道）の両端を a, b とすると、どの頂点 U からも、一番遠い頂点は a か b のどちらかです。だから、

- a までの距離が K 以上 → U から a への道の途中に答えがある
- b までの距離が K 以上 → U から b への道の途中に答えがある
- どちらも K より小さい → 答えはない

### 道の途中の頂点

a を根にすると、U から a への道は、親をたどる道です。答えは「U の K 個上の頂点」になります。

質問を先に読んでおき、a から深さ優先探索をします。`path[深さ]` に今の道の頂点を書いていけば、U に着いたとき、答えは `path[U の深さ − K]` です。b についても同じことをします。

## 小さい例で確認

入力
```text
4
1 2
2 3
2 4
2
1 2
2 2
```

出力
```text
3
-1
```

1 からの距離2は 3 と 4（どちらでもよい）、2 からの距離2はありません。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for i in range(1, 2 * N - 1, 2):
        a, b = data[i], data[i + 1]
        graph[a].append(b)
        graph[b].append(a)
    Q = data[2 * N - 1]
    queries = [[] for _ in range(N + 1)]
    for q in range(Q):
        queries[data[2 * N + 2 * q]].append((data[2 * N + 1 + 2 * q], q))
    ans = [-1] * Q

    def search(root):  # 深さ優先探索。一番遠い頂点を返す
        depth = [-1] * (N + 1)
        depth[root] = 0
        path = [0] * (N + 1)
        stack = [root]
        far = root
        while stack:
            v = stack.pop()
            d = depth[v]
            path[d] = v  # これより浅い所は、v の先祖が入っている
            if d > depth[far]:
                far = v
            for k, q in queries[v]:
                if k <= d:
                    ans[q] = path[d - k]
            for to in graph[v]:
                if depth[to] < 0:
                    depth[to] = d + 1
                    stack.append(to)
        return far

    a = search(1)  # ここで見つかった答えも正しい
    b = search(a)
    search(b)
    print("\n".join(map(str, ans)))


main()
```

計算量：O(N + Q)

## 間違えやすいところ

- 質問ごとに親を K 回たどると、最大で400億回になります。

## 覚えておきたいこと

木で「一番遠い頂点」は**直径の端**。K 個上の先祖は、**探索中の道**を覚えておけばすぐ分かる。
