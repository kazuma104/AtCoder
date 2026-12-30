# ABC284 E - Count Simple Paths

[問題ページ](https://atcoder.jp/contests/abc284/tasks/abc284_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：数えすぎる前に止める**

## 問題の要約

どの頂点の辺も10本以下のグラフで、頂点 1 から始まり、同じ頂点を2回通らない道の個数を K とします。min(K, 10^6) を答えてください。

- N, M ≤ 2×10^5

## 考え方

道の個数は、とても多くなることがあります。しかし、答えるのは100万までなので、**100万個見つけたら止めれば**よいです。

深さ優先探索（DFS）で、道を1本ずつ伸ばしていきます。

- 頂点に入る：道が1本見つかったので、+1。その頂点に「通っている」印を付ける
- 隣の、印のない頂点へ進む
- もどるとき：印を**消す**（別の道では、また通れるから）

頂点に入るのは100万回まで、1回につき辺は10本までなので、約1000万回です。

道は最大20万頂点まで長くなるので、再帰の代わりにスタックを使います。

## 小さい例で確認

入力
```text
3 3
1 2
2 3
1 3
```

出力
```text
5
```

1、1-2、1-2-3、1-3、1-3-2 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    graph = [[] for _ in range(N + 1)]
    for i in range(M):
        u, v = data[2 + 2 * i], data[3 + 2 * i]
        graph[u].append(v)
        graph[v].append(u)
    LIMIT = 10**6
    using = [False] * (N + 1)
    count = 0
    stack = [1]
    while stack:
        v = stack.pop()
        if v < 0:  # もどるとき
            using[-v] = False
            continue
        count += 1
        if count == LIMIT:
            break
        using[v] = True
        stack.append(-v)
        for u in graph[v]:
            if not using[u]:
                stack.append(u)
    print(count)


main()
```

計算量：O(10^6 × 10)

## 間違えやすいところ

- 頂点1だけの道も、1個と数えます。

## 覚えておきたいこと

「上限まででよい」なら、**上限に着いたら止める**だけで間に合う。
