# ABC291 Ex - Balanced Tree

[問題ページ](https://atcoder.jp/contests/abc291/tasks/abc291_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：重心で分けていくと、つり合う木になる**

## 問題の要約

木 T が与えられます。次の条件を満たす根付き木 R を1つ作ってください。

- R での x と y の最小共通祖先が z なら、T で x と y を結ぶ道の上に z がある
- R のどの頂点も、部分木の大きさの2倍が、親の部分木の大きさ以下

- N ≤ 10^5

## 考え方

これは**重心分解**の木そのものです。

### 重心

木の**重心**とは、「取り除くと、残りのどのかたまりも、元の大きさの**半分以下**になる頂点」です。必ず1つはあります。

### 作り方

1. T の重心を R の根にする
2. 重心を取り除いて、いくつかのかたまりに分ける
3. それぞれのかたまりで同じことをして、できた木の根を、1 の重心の子にする

かたまりは半分以下なので、2つ目の条件を満たします。また、違うかたまりの2頂点を結ぶ道は必ず重心を通るので、1つ目の条件も満たします。

大きさが半分ずつになるので、深さは多くても `log N` で、全体で O(N log N) です。

## 小さい例で確認

入力
```text
4
1 2
2 3
3 4
```

出力
```text
3 1 -1 3
```

3 を根にすると、残りは {1, 2} と {4} です。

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
    ans = [0] * (N + 1)
    removed = [False] * (N + 1)
    size = [0] * (N + 1)
    parent = [0] * (N + 1)
    tasks = [(1, -1)]  # (かたまりの中の頂点, R での親)
    while tasks:
        s, p = tasks.pop()
        parent[s] = 0
        order = [s]
        for v in order:
            size[v] = 1
            for u in graph[v]:
                if u != parent[v] and not removed[u]:
                    parent[u] = v
                    order.append(u)
        n = len(order)
        # 後ろから見て、部分木の大きさが初めて半分以上になる頂点が重心
        for v in reversed(order):
            if 2 * size[v] >= n:
                break
            size[parent[v]] += size[v]
        ans[v] = p
        removed[v] = True
        for u in graph[v]:
            if not removed[u]:
                tasks.append((u, v))
    print(*ans[1:])


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 重心は2つあることもあります。どちらを選んでも正解です。

## 覚えておきたいこと

木を半分ずつに分けるなら**重心分解**。深さが log になる。
