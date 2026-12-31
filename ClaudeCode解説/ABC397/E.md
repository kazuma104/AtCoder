# ABC397 E - Path Decomposition of a Tree

[問題ページ](https://atcoder.jp/contests/abc397/tasks/abc397_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：下から順に、長さ K の道を切り取る**

## 問題の要約

NK 頂点の木を、K 頂点の道 N 本に、ちょうど分けられるかどうかを答えてください。

- NK ≤ 2×10^5

## 考え方

木を、葉の方から順に処理します。頂点 v の下で、まだ道が完成していない部分は、v につながっていなければ、もう完成できません。

`rest[v]` = v を一番上とする、**のばしている途中の道**の頂点数（完成していれば 0）

v の子のうち、途中の道（rest > 0）があるものの個数で分けます。

- 0 個：v から新しい道を始める。長さ 1
- 1 個：それに v をつなげる。長さ + 1
- 2 個：v で2本をつなげる。もう上へはのばせないので、**ちょうど K** でなければならない
- 3 個以上：できない

長さが K になったら、道が完成して `rest[v] = 0` です。K をこえたらできません。

最後に、根の rest が 0 なら `Yes` です。

## 小さい例で確認

入力
```text
3 2
1 3
2 3
3 4
4 5
4 6
```

出力
```text
No
```

3 に、葉の 1 と 2 がつながっているので、できません。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, K = data[0], data[1]
    n = N * K
    graph = [[] for _ in range(n + 1)]
    for u, v in zip(data[2::2], data[3::2]):
        graph[u].append(v)
        graph[v].append(u)
    parent = [0] * (n + 1)
    order = [1]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)
    total = [1] * (n + 1)  # v と、つながる途中の道の頂点数
    count = [0] * (n + 1)  # 途中の道がある子の個数
    for v in reversed(order):
        size = total[v]
        if size > K or count[v] > 2 or (count[v] == 2 and size < K):
            print("No")
            return
        if size < K:
            total[parent[v]] += size
            count[parent[v]] += 1
    print("Yes" if total[0] == 1 else "No")


main()
```

計算量：O(NK)

## 間違えやすいところ

- 2本をつなげた道は、上の頂点へはのばせません。

## 覚えておきたいこと

木を道に分ける問題は、**葉から順に**、上へのばせる道の長さを持って決めていく。
