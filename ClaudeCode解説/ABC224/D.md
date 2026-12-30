# ABC224 D - 8 Puzzle on Graph

[問題ページ](https://atcoder.jp/contests/abc224/tasks/abc224_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：状態を全部まわるBFS**

## 問題の要約

9個の頂点のグラフの上に、8個のコマがあります。空いている頂点に、隣のコマを動かせます。コマ j が頂点 j にいる状態にする、最小の回数を求めてください（無理なら −1）。

## 考え方

コマの置き方は `9!` = 362880 通りしかありません。置き方を1つの頂点と考えて、**幅優先探索（BFS）**をします。

状態は、「頂点 1〜9 に、どのコマがあるか」を並べた**文字列**で表します（空いている所は 9）。目標は `"123456789"` です。

空いている頂点の隣を全部試し、文字を入れ替えて新しい状態を作ります。

## 小さい例で確認

入力
```text
2
1 9
1 2
9 2 3 4 5 6 7 8
```

出力
```text
1
```

コマ1を、頂点9から頂点1へ動かします。

## コード

```python
def main():
    M = int(input())
    graph = [[] for _ in range(9)]
    for _ in range(M):
        u, v = map(int, input().split())
        graph[u - 1].append(v - 1)
        graph[v - 1].append(u - 1)
    P = list(map(int, input().split()))

    start = ["9"] * 9
    for j, p in enumerate(P, 1):
        start[p - 1] = str(j)
    start = "".join(start)
    goal = "123456789"
    dist = {start: 0}
    queue = [start]
    for state in queue:
        if state == goal:
            break
        d = dist[state] + 1
        empty = state.index("9")
        for v in graph[empty]:
            piece = state[v]
            new = state.replace("9", "0").replace(piece, "9").replace("0", piece)
            if new not in dist:
                dist[new] = d
                queue.append(new)
    print(dist.get(goal, -1))


main()
```

計算量：O(9! × 辺の数)

## 間違えやすいところ

- 入力は「コマ j がどの頂点にあるか」です。「頂点にどのコマがあるか」に直します。

## 覚えておきたいこと

パズルの最短手数は、**盤面を頂点とする BFS**。
