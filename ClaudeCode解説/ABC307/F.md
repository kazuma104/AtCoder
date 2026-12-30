# ABC307 F - Virus 2

[問題ページ](https://atcoder.jp/contests/abc307/tasks/abc307_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1日ごとに、その日の距離で広げる**

## 問題の要約

N 個の部屋と、長さのある通路があります。最初に K 人が感染しています。i 日目には、前の日の夜に感染していた人から距離 X_i 以内の部屋の人が感染します。それぞれの人が何日目に感染するか答えてください（しなければ −1）。

- N, M, D ≤ 3×10^5

## 考え方

1日ごとに、感染した人たちから**ダイクストラ法**で X_i まで広げます。ただし、毎日全員から始めると遅いので、必要な辺だけを使います。

### 境目の辺をヒープで持つ

「感染した人から、まだ感染していない人への辺」を、長さの小さい順のヒープ `border` に入れておきます。

i 日目には、

1. `border` から、長さが X_i 以下の辺を全部取り出す。その先の部屋が、今日の始まりになる
2. その日のヒープで、距離が X_i をこえない間、ダイクストラ法で広げる
3. 今日感染した人から出る辺を、`border` に入れる（明日から使う）

どの辺も、`border` に入るのは2回まで、その日のヒープに入るのも数回までなので、全体で O(M log M) です。

## 小さい例で確認

入力
```text
4 4
1 2 2
2 3 1
2 4 3
3 4 2
1
1
2
3 3
```

出力
```text
0
1
1
2
```

1日目は距離3以内の 2, 3 まで、2日目は 4 まで広がります。

## コード

```python
import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    graph = [[] for _ in range(N + 1)]
    pos = 2
    for _ in range(M):
        u, v, w = data[pos:pos + 3]
        pos += 3
        graph[u].append((v, w))
        graph[v].append((u, w))
    K = data[pos]
    first = data[pos + 1:pos + 1 + K]
    pos += 1 + K
    X = data[pos + 1:]
    day = [-1] * (N + 1)
    border = []
    for v in first:
        day[v] = 0
    for v in first:
        for u, w in graph[v]:
            if day[u] < 0:
                heappush(border, (w, u))
    for i, x in enumerate(X, 1):
        heap = []
        while border and border[0][0] <= x:
            item = heappop(border)
            if day[item[1]] < 0:
                heappush(heap, item)
        new = []
        while heap:
            d, v = heappop(heap)
            if day[v] >= 0:
                continue
            day[v] = i
            new.append(v)
            for u, w in graph[v]:
                if day[u] < 0 and d + w <= x:
                    heappush(heap, (d + w, u))
        for v in new:
            for u, w in graph[v]:
                if day[u] < 0:
                    heappush(border, (w, u))
    print("\n".join(map(str, day[1:])))


main()
```

計算量：O((N + M) log M + D)

## 間違えやすいところ

- 「残りの距離」は次の日に持ちこせません。毎日 X_i から始まります。

## 覚えておきたいこと

「日ごとの距離で広がる」問題は、**境目の辺だけ**を持って、その日のダイクストラ法を行う。
