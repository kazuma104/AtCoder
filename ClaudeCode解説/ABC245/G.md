# ABC245 G - Foreign Friends

[問題ページ](https://atcoder.jp/contests/abc245/tasks/abc245_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：違う国の近い2人を覚えるダイクストラ法**

## 問題の要約

N 人がそれぞれ国 A_i に属し、L 人の人気者がいます。コスト C の M 本のつながりがあります。人ごとに、**自分と違う国**の人気者とつながるための最小コストを求めてください。

- N, M ≤ 10^5

## 考え方

人 i から違う国の人気者への最短距離を求めればよいです。

国ごとにダイクストラ法をすると遅いので、全部の人気者から**同時に**始めます。それぞれの人について、

- 一番近い人気者の国と距離
- **それと違う国**の中で、一番近い人気者の国と距離

の2つを覚えます。自分の国が1つ目と同じなら、2つ目を答えます。

### 2回まで通るダイクストラ法

ヒープから (距離, 人, 国) を取り出したとき、

- その人にまだ 2 つ記録がなく、同じ国の記録もないなら、記録して隣の人へ進める
- そうでなければ捨てる

1人について多くても2回しか進まないので、普通のダイクストラ法の2倍くらいで済みます。

## 小さい例で確認

入力
```text
3 2 2 2
1 1 2
1 3
1 2 4
2 3 5
```

出力
```text
9 5 9
```

人1（国1）から、国2の人気者3までは 4 + 5 = 9 です。

## コード

```python
import sys
from heapq import heappush, heappop
input = sys.stdin.readline

N, M, K, L = map(int, input().split())
A = [0] + list(map(int, input().split()))
B = list(map(int, input().split()))
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v, c = map(int, input().split())
    graph[u].append((v, c))
    graph[v].append((u, c))

found = [[] for _ in range(N + 1)]  # (国, 距離) を 2 つまで
heap = [(0, b, A[b]) for b in B]
heap.sort()
while heap:
    d, v, country = heappop(heap)
    if len(found[v]) == 2 or (found[v] and found[v][0][0] == country):
        continue
    found[v].append((country, d))
    for to, c in graph[v]:
        if len(found[to]) < 2:
            heappush(heap, (d + c, to, country))

ans = []
for v in range(1, N + 1):
    ans.append(-1)
    for country, d in found[v]:
        if country != A[v]:
            ans[-1] = d
            break
print(*ans)
```

計算量：O((N + M) log N)

## 間違えやすいところ

- 2つ目は「2番目に近い人気者」ではなく、**1つ目と違う国**の中で一番近いものです。

## 覚えておきたいこと

「自分と違うもの」の最小は、**種類の違う上位2つ**を持っておけば答えられる。
