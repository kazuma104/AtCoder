# ABC223 D - Restricted Permutation

[問題ページ](https://atcoder.jp/contests/abc223/tasks/abc223_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：小さい番号から選ぶトポロジカルソート**

## 問題の要約

1〜N の順列のうち、「A_i は B_i より前」という M 個の条件を全部満たす、辞書順で最小のものを求めてください（なければ −1）。

- N, M ≤ 2×10^5

## 考え方

A_i → B_i という矢印のグラフを考えます。先頭に置けるのは、「前に来るべき数がもう残っていない」数だけです。

辞書順で最小にしたいので、置けるものの中から**いつも一番小さい数**を選びます。最小を取り出すのに**ヒープ**を使います。

1. 入ってくる矢印の数が 0 の頂点を、ヒープに入れる
2. 最小の v を取り出して並べる
3. v から出る矢印を消す。矢印の数が 0 になった頂点を、ヒープに入れる

全部並べられなければ、条件が輪になっているので −1 です。

## 小さい例で確認

入力
```text
3 2
2 1
3 1
```

出力
```text
2 3 1
```

最初に置けるのは 2 と 3 です。

## コード

```python
import sys
from heapq import heapify, heappush, heappop
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
count = [0] * (N + 1)  # 入ってくる矢印の数
for _ in range(M):
    a, b = map(int, input().split())
    graph[a].append(b)
    count[b] += 1

heap = [v for v in range(1, N + 1) if count[v] == 0]
heapify(heap)
answer = []
while heap:
    v = heappop(heap)
    answer.append(v)
    for to in graph[v]:
        count[to] -= 1
        if count[to] == 0:
            heappush(heap, to)
print(*answer if len(answer) == N else [-1])
```

計算量：O((N + M) log N)

## 間違えやすいところ

- 同じ条件が2回出てくることもありますが、矢印の数を2回数え、2回消すので問題ありません。

## 覚えておきたいこと

「順番の条件 + 辞書順最小」は、**ヒープを使ったトポロジカルソート**。
