# ABC254 E - Small d and k

[問題ページ](https://atcoder.jp/contests/abc254/tasks/abc254_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：近くの頂点だけを調べる**

## 問題の要約

どの頂点も辺が3本以下のグラフで、「頂点 x から距離 k 以下の頂点の番号の合計」を答えてください（質問は Q 個、k ≤ 3）。

- N, Q ≤ 1.5×10^5

## 考え方

辺が3本以下で、距離が3以下なので、着ける頂点は多くても

```
1 + 3 + 3×2 + 3×2×2 = 22 個
```

しかありません。だから、質問のたびに**幅優先探索（BFS）**をしても間に合います。

全部の頂点の印を毎回消すと遅いので、着いた頂点だけを集合に入れます。

## 小さい例で確認

入力
```text
4 3
1 2
2 3
3 4
2
1 2
4 0
```

出力
```text
6
4
```

1 から距離2以下は 1, 2, 3 で合計 6 です。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)
for _ in range(int(input())):
    x, k = map(int, input().split())
    seen = {x}
    now = [x]
    for _ in range(k):
        following = []
        for v in now:
            for to in graph[v]:
                if to not in seen:
                    seen.add(to)
                    following.append(to)
        now = following
    print(sum(seen))
```

計算量：O(N + M + 22Q)

## 間違えやすいところ

- 質問ごとに長さ N の表を作り直すと、間に合いません。

## 覚えておきたいこと

制約に「次数3以下」「距離3以下」があれば、**近くを直接調べるだけ**でよい。
