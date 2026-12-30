# ABC299 E - Nearest Black Vertex

[問題ページ](https://atcoder.jp/contests/abc299/tasks/abc299_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：黒にできない頂点を先に消す**

## 問題の要約

つながったグラフの頂点を白か黒に塗ります。K 個の条件「頂点 p から一番近い黒の頂点までの距離がちょうど d」を全部満たし、黒が1個以上あるように塗れるか判定し、塗り方を1つ答えてください。

- N, M ≤ 2000

## 考え方

条件 (p, d) は、次の2つに分けられます。

1. p からの距離が d より**小さい**頂点は、全部白
2. p からの距離が**ちょうど d** の頂点に、黒が少なくとも1つある

黒が多いほど、2 の条件は満たしやすくなります。だから、まず 1 によって白にしなければならない頂点を全部白にして、**残りは全部黒**にします。

その塗り方で、2 の条件を全部確かめます。1つでもだめなら、どう塗ってもだめです。

距離は、p ごとに BFS をして求めます。`K × (N + M)` = 800万回くらいです。

## 小さい例で確認

入力
```text
5 5
1 2
2 3
3 1
3 4
4 5
2
1 0
5 2
```

出力
```text
Yes
11100
```

5 から距離 0, 1 の 5 と 4 は白です。

## コード

```python
import sys
input = sys.stdin.readline


def main():
    N, M = map(int, input().split())
    graph = [[] for _ in range(N)]
    for _ in range(M):
        u, v = map(int, input().split())
        graph[u - 1].append(v - 1)
        graph[v - 1].append(u - 1)
    black = [True] * N
    exact = []  # 条件ごとの、ちょうど d の距離の頂点
    for _ in range(int(input())):
        p, d = map(int, input().split())
        dist = [-1] * N
        dist[p - 1] = 0
        queue = [p - 1]
        just = []
        for v in queue:
            if dist[v] == d:
                just.append(v)
                continue  # これより遠くは調べなくてよい
            black[v] = False
            for u in graph[v]:
                if dist[u] < 0:
                    dist[u] = dist[v] + 1
                    queue.append(u)
        exact.append(just)
    if any(black) and all(any(black[v] for v in just) for just in exact):
        print("Yes")
        print("".join("1" if b else "0" for b in black))
    else:
        print("No")


main()
```

計算量：O(K(N + M))

## 間違えやすいところ

- K = 0 のときも、黒が1個以上必要です。全部黒にすればよいです。

## 覚えておきたいこと

「多いほど良い」なら、**だめなもの以外を全部選んで**、最後に確かめる。
