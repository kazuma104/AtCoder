# ABC261 Ex - Game on Graph

[問題ページ](https://atcoder.jp/contests/abc261/tasks/abc261_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：終わりから逆向きのダイクストラ**

## 問題の要約

有向グラフの上で、2人が交互にコマを動かします。先手は「有限回で終わること」を最優先にして合計を小さく、後手は「終わらないこと」を最優先にして合計を大きくしようとします。結果を求めてください。

- N, M ≤ 2×10^5

## 考え方

状態を「(今の頂点, 今どちらの番か)」とします。出る辺がない頂点は、ゲームが終わるので合計 0 です。ここから**逆向き**に、値の小さい順に決めていきます（ダイクストラ法）。

### 先手の番の状態

行ける先の中で、値の一番小さいものを選びます。小さい順に決まるので、**初めて届いた値**で決定です（普通のダイクストラ法と同じ）。

### 後手の番の状態

行ける先の中で、値の一番大きいものを選びます。行ける先に**1つでも決まらないもの**があれば、後手はそこへ行って終わらせません。だから、行ける先が**全部決まってから**、その最大で決定します。まだ決まっていない行き先の数を数えておきます。

最後まで決まらなかった状態は、終わらない（INFINITY）です。

## 小さい例で確認

入力
```text
3 3 1
1 2 5
2 3 2
2 1 1
```

出力
```text
INFINITY
```

後手は頂点2から頂点1へもどれるので、終わりません。

## コード

```python
import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, start = data[:3]
    back = [[] for _ in range(N + 1)]
    rest = [0] * (N + 1)  # 後手の番：まだ決まっていない行き先の数
    for i in range(3, 3 + 3 * M, 3):
        a, b, c = data[i:i + 3]
        back[b].append((a, c))
        rest[a] += 1
    first = [-1] * (N + 1)  # 先手の番の値
    second = [-1] * (N + 1)  # 後手の番の値
    largest = [0] * (N + 1)
    heap = []
    for v in range(1, N + 1):
        if rest[v] == 0:
            heap.append((0, v, 0))
            heap.append((0, v, 1))
    heap.sort()
    while heap:
        d, v, turn = heappop(heap)
        if turn == 0:  # 先手の番の値が決まる
            if first[v] >= 0:
                continue
            first[v] = d
            for u, c in back[v]:  # 1 つ前は後手の番
                largest[u] = max(largest[u], d + c)
                rest[u] -= 1
                if rest[u] == 0:
                    heappush(heap, (largest[u], u, 1))
        else:
            second[v] = d
            for u, c in back[v]:  # 1 つ前は先手の番
                if first[u] < 0:
                    heappush(heap, (d + c, u, 0))
    print(first[start] if first[start] >= 0 else "INFINITY")


main()
```

計算量：O((N + M) log M)

## 間違えやすいところ

- 輪があるグラフなので、普通の再帰では計算できません。

## 覚えておきたいこと

グラフの上のゲームは、**終わりの状態から逆向きに**決めていく。後手は「全部決まったら」。
