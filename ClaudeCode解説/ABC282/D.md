# ABC282 D - Make Bipartite 2

[問題ページ](https://atcoder.jp/contests/abc282/tasks/abc282_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：つなぐと二部グラフでなくなる組を除く**

## 問題の要約

グラフ G に辺を1本足して、二部グラフのままにできる頂点の組 (u, v) の個数を求めてください（すでに辺がある組は除く）。

- N, M ≤ 2×10^5

## 考え方

まず、G が二部グラフでなければ、辺を足しても二部グラフにはならないので、答えは **0** です。

二部グラフのとき、つながっている部分（連結成分）ごとに、白と黒に塗り分けます。辺を足せないのは、

- すでに辺がある組：M 個
- **同じ成分で同じ色**の組：足すと、同じ色同士がつながってしまう

だけです。違う成分同士なら、片方の色を全部逆にできるので、いつでも足せます。

だから、

```
答え = N(N−1)/2 − M − Σ（成分ごとに、白の組の数 + 黒の組の数）
```

です。すでにある辺は、必ず違う色同士なので、2回引くことはありません。

## 小さい例で確認

入力
```text
4 2
1 2
2 3
```

出力
```text
3
```

(1,3) は同じ色なのでだめ、(1,4), (2,4), (3,4) はよいです。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    graph = [[] for _ in range(N + 1)]
    for i in range(M):
        u, v = data[2 + 2 * i], data[3 + 2 * i]
        graph[u].append(v)
        graph[v].append(u)
    color = [-1] * (N + 1)
    ans = N * (N - 1) // 2 - M
    for s in range(1, N + 1):
        if color[s] >= 0:
            continue
        color[s] = 0
        queue = [s]
        for v in queue:
            for u in graph[v]:
                if color[u] < 0:
                    color[u] = 1 - color[v]
                    queue.append(u)
                elif color[u] == color[v]:
                    print(0)
                    return
        black = sum(color[v] for v in queue)
        white = len(queue) - black
        ans -= black * (black - 1) // 2 + white * (white - 1) // 2
    print(ans)


main()
```

計算量：O(N + M)

## 間違えやすいところ

- グラフはつながっているとは限りません。

## 覚えておきたいこと

「できる組」が数えにくければ、**全部の組から「できない組」を引く**。
