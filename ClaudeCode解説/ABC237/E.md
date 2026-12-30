# ABC237 E - Skiing

[問題ページ](https://atcoder.jp/contests/abc237/tasks/abc237_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：標高差で費用をマイナスにしない**

## 問題の要約

スキー場で、坂を下ると標高差だけ楽しさが増え、上ると標高差の2倍だけ減ります。広場 1 から始めて、好きな所で終わるとき、楽しさの最大値を求めてください。

- N, M ≤ 2×10^5

## 考え方

増えることと減ることが混ざっているので、そのままでは**ダイクストラ法**が使えません。

### 言いかえ

もし上りも「標高差と同じだけ」減るなら、楽しさは途中の道に関係なく `H_1 − H_v` です。

実際には、上るときに、もう1回分（標高差）余計に減ります。だから、

```
楽しさ = H_1 − H_v − (上った標高差の合計)
```

「上った標高差の合計」を最小にすればよいです。これは「下りは 0、上りは標高差」という 0 以上の費用なので、ダイクストラ法が使えます。

## 小さい例で確認

入力
```text
3 2
5 1 4
1 2
2 3
```

出力
```text
4
```

1 → 2 で 4 増えて終わります。

## コード

```python
import sys
from heapq import heappush, heappop
input = sys.stdin.readline

N, M = map(int, input().split())
H = [0] + list(map(int, input().split()))
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

INF = 10**18
dist = [INF] * (N + 1)  # 上った標高差の合計の最小
dist[1] = 0
heap = [(0, 1)]
while heap:
    d, v = heappop(heap)
    if d > dist[v]:
        continue
    for to in graph[v]:
        new = d + max(0, H[to] - H[v])
        if new < dist[to]:
            dist[to] = new
            heappush(heap, (new, to))
print(max(H[1] - H[v] - dist[v] for v in range(1, N + 1)))
```

計算量：O(M log N)

## 間違えやすいところ

- 費用にマイナスがあるまま普通のダイクストラ法を使うと、正しく求まりません。

## 覚えておきたいこと

費用がマイナスになるときは、**頂点の高さ（ポテンシャル）の差**を分けて、0 以上に直す。
