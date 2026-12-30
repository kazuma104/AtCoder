# ABC490 D - Colored Passage Seals

[問題ページ](https://atcoder.jp/contests/abc490/tasks/abc490_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：8色なので、買うシールの組を全部試す**

## 問題の要約

N 個の地点と M 本の通路があり、通路は 8 色のどれかです。色 c の通路を通るには、P_c 円のシールが必要です。合計 Y 円まで買えるとき、地点 1 から N までの、通る通路の本数の最小を求めてください（行けなければ −1）。

- N, M ≤ 5000

## 考え方

色は 8 種類しかないので、シールの買い方は `2^8 = 256` 通りです。全部試します。

合計が Y 円以下の買い方ごとに、買った色の通路だけを使って、**幅優先探索**で最短の本数を求めます。一番小さいものが答えです。

1回の探索は O(N + M) なので、全部で 256 × 15000 ≒ 400 万回くらいです。

今までの答えより遠くなったら、そこで探索をやめます。

## 小さい例で確認

入力
```text
3 3 5
3 3 9 9 9 9 9 9
1 2 1
2 3 2
1 3 3
```

出力
```text
-1
```

色 1 と 2 で 6 円、色 3 は 9 円なので、どちらも買えません。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, Y = data[:3]
    P = data[3:11]
    graph = [[] for _ in range(N + 1)]
    for i in range(11, 11 + 3 * M, 3):
        u, v, c = data[i], data[i + 1], 1 << (data[i + 2] - 1)
        graph[u].append((v, c))
        graph[v].append((u, c))
    INF = 1 << 30
    ans = INF
    for mask in range(256):
        if sum(P[c] for c in range(8) if mask >> c & 1) > Y:
            continue
        dist = [INF] * (N + 1)
        dist[1] = 0
        queue = [1]
        for v in queue:
            d = dist[v] + 1
            if d >= ans:
                break
            for u, c in graph[v]:
                if mask & c and dist[u] == INF:
                    dist[u] = d
                    queue.append(u)
        ans = min(ans, dist[N])
    print(ans if ans < INF else -1)


main()
```

計算量：O(2^8 × (N + M))

## 間違えやすいところ

- 安いシールから順に買えばよいとは限りません。

## 覚えておきたいこと

種類が 8 くらいなら、**選び方を全部試す**。
