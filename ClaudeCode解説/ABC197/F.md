# ABC197 F - Construct a Palindrome

[問題ページ](https://atcoder.jp/contests/abc197/tasks/abc197_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：両端から同時に歩く**

## 問題の要約

文字の書かれた辺を持つグラフで、頂点 1 から N へ進み、通った辺の文字を並べます。回文になる最短の長さを求めてください（無理なら −1）。

- N, M ≤ 1000

## 考え方

回文は、前から読んでも後ろから読んでも同じです。だから、**1 からと N からの両方**で、同時に同じ文字の辺を進みます。

状態を「2人の場所の組 (a, b)」とします。2人が同じ文字の辺を1本ずつ進むと、回文が外側から2文字分決まります。

(1, N) から始めて**幅優先探索**を行います。d 回進んだとき、

- 2人が同じ頂点にいる → 長さ `2d`
- 2人が1本の辺でつながっている → 真ん中にその1文字を入れて `2d + 1`

これらの最小が答えです。

状態は最大で100万個なので、**PyPy** での提出をおすすめします。

## 小さい例で確認

入力
```text
3 2
1 2 a
2 3 a
```

出力
```text
2
```

両側から a で進むと、2人とも頂点2に着き、長さ2です。

## コード

```python
import sys
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [{} for _ in range(N)]  # 文字ごとの行き先
near = set()  # 辺でつながっている組
for _ in range(M):
    a, b, c = input().split()
    a, b = int(a) - 1, int(b) - 1
    graph[a].setdefault(c, set()).add(b)
    graph[b].setdefault(c, set()).add(a)
    near.add(a * N + b)
    near.add(b * N + a)

INF = float("inf")
dist = [-1] * (N * N)
start = N - 1  # 場所の組 (a, b) を a * N + b で表す
dist[start] = 0
queue = [start]
best = INF
for v in queue:
    a, b = divmod(v, N)
    d = dist[v]
    if 2 * d >= best:
        break
    if a == b:
        best = min(best, 2 * d)
    elif v in near:
        best = min(best, 2 * d + 1)
    for c, nexts in graph[a].items():
        if c in graph[b]:
            for x in nexts:
                for y in graph[b][c]:
                    to = x * N + y
                    if dist[to] < 0:
                        dist[to] = d + 1
                        queue.append(to)
print(best if best < INF else -1)
```

計算量：O(N² + M²)

## 間違えやすいところ

- 奇数の長さの回文（真ん中が1文字）を忘れないようにします。

## 覚えておきたいこと

回文の道は、**両端から同時に**進める。
