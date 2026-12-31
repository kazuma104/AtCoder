# ABC218 F - Blocked Roads

[問題ページ](https://atcoder.jp/contests/abc218/tasks/abc218_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最短経路の辺だけ調べ直す**

## 問題の要約

有向グラフの辺を1本ずつ通れなくしたとき、それぞれの場合の、頂点 1 から N への最短距離を求めてください（着けなければ −1）。

- N ≤ 400、M ≤ N(N−1)

## 考え方

辺は最大で約16万本あり、毎回探索すると遅すぎます。

まず、普通に最短経路を**1本**見つけます。この経路に**使われていない**辺を通れなくしても、答えは変わりません。

経路に使われる辺は最大で N−1 = 399 本だけです。だから、その辺についてだけ、幅優先探索をやり直せば十分です。

それでも最大で約6400万回になるので、**PyPy** での提出をおすすめします。

## 小さい例で確認

入力
```text
3 3
1 2
1 3
2 3
```

出力
```text
1
2
1
```

最短は 1→3 です。これを通れなくすると 1→2→3 で 2 です。

## コード

```python
import sys


def main():
    input = sys.stdin.readline
    N, M = map(int, input().split())
    graph = [[] for _ in range(N + 1)]
    edges = []
    for _ in range(M):
        s, t = map(int, input().split())
        graph[s].append(t)
        edges.append((s, t))

    def search(ng):
        # 辺 ng を通らずに探索し、1つ前の頂点の表を返す
        before = [-1] * (N + 1)
        before[1] = 0
        queue = [1]
        for v in queue:
            for to in graph[v]:
                if before[to] < 0 and (v, to) != ng:
                    before[to] = v
                    if to == N:
                        return before
                    queue.append(to)
        return before

    def path(before):
        # N から 1 へ戻りながら、使った辺を集める
        used = []
        v = N
        while before[v] > 0:
            used.append((before[v], v))
            v = before[v]
        return used

    used = path(search((0, 0)))
    normal = len(used) or -1
    changed = {e: len(path(search(e))) or -1 for e in used}
    print("\n".join(str(changed.get(e, normal)) for e in edges))


main()
```

計算量：O(NM)

## 間違えやすいところ

- 最短経路が何本あっても、1本だけを調べれば十分です。

## 覚えておきたいこと

「1つ除いたら」の問題は、**答えに使われているものだけ**調べ直す。
