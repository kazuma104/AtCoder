# ABC137 E - Coins Respawn

[問題ページ](https://atcoder.jp/contests/abc137/tasks/abc137_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ベルマン・フォード法**

## 問題の要約

一方通行の辺を通るたびにコインが C 枚もらえます。頂点 N で終わるとき、かかった時間（辺の数）× P 枚を支払います（足りなければ全部払って 0）。最後に残る枚数の最大値を求めてください。いくらでも増やせるなら −1 です。

- N ≤ 2500、M ≤ 5000

## 考え方

### 支払いを辺ごとに分ける

辺を1本通るたびに P 枚払うと考えれば、辺の価値は `C − P` です。すると、これは「**最長の道**」を求める問題になります。

負の価値の辺もあるので、ベルマン・フォード法を使います。答えがマイナスなら 0 です。

### いくらでも増やせる場合

価値の増える閉路があると、何度も回れます。ただし、頂点 1 から行けて、N へ行ける閉路だけが問題です。

最初に、**1 から行けて N へ行ける頂点**だけを残します。そのうえで、N 回目の更新でも値が増えたら −1 です。

（ABC061 D と同じ解き方です。）

## 小さい例で確認

入力
```text
3 3 10
1 2 20
2 3 5
1 3 12
```

出力
```text
5
```

1→2→3 は 25 − 20 = 5、1→3 は 12 − 10 = 2 です。

## コード

```python
import sys
input = sys.stdin.readline

N, M, P = map(int, input().split())
edges = []
for _ in range(M):
    a, b, c = map(int, input().split())
    edges.append((a, b, c - P))


def reachable(start, pairs):
    graph = [[] for _ in range(N + 1)]
    for a, b in pairs:
        graph[a].append(b)
    seen = {start}
    stack = [start]
    while stack:
        v = stack.pop()
        for u in graph[v]:
            if u not in seen:
                seen.add(u)
                stack.append(u)
    return seen


useful = reachable(1, [(a, b) for a, b, c in edges])
useful &= reachable(N, [(b, a) for a, b, c in edges])
edges = [(a, b, c) for a, b, c in edges if a in useful and b in useful]


def solve():
    score = [-10**18] * (N + 1)
    score[1] = 0
    for _ in range(N):
        updated = False
        for a, b, c in edges:
            if score[a] + c > score[b]:
                score[b] = score[a] + c
                updated = True
        if not updated:
            return max(0, score[N])
    return -1  # N 回目にも更新が起きた


print(solve())
```

計算量：O(NM)

## 間違えやすいところ

- 支払う枚数が足りないときは、借金にはならず 0 枚になります。

## 覚えておきたいこと

「時間 × P を払う」は、**1歩ごとに P 払う**と考える。
