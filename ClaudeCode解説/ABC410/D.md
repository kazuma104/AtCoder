# ABC410 D - XOR Shortest Walk

[問題ページ](https://atcoder.jp/contests/abc410/tasks/abc410_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：「頂点と、今までの XOR」を1つの場所と考える**

## 問題の要約

有向グラフの辺に重みがあります。頂点 1 から N への道（同じ頂点や辺を何回通ってもよい）の、重みの XOR の最小を求めてください。

- N, M ≤ 1000、W < 2^10

## 考え方

同じ頂点に来ても、今までの XOR が違えば、別の状態です。そこで、`(頂点, 今までの XOR)` を1つの場所と考えます。

XOR は 1024 通りしかないので、場所は `1000 × 1024` = 約100万個、移動は `M × 1024` = 約100万本です。(1, 0) から**幅優先探索**で行ける場所を全部調べ、(N, x) に行ける一番小さい x を答えます。

## 小さい例で確認

入力
```text
3 4
1 2 6
2 3 1
2 2 5
3 1 7
```

出力
```text
2
```

1 → 2 の後、2 の輪を1回通ると 6 ^ 5 ^ 1 = 2 になります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    graph = [[] for _ in range(N)]
    for a, b, w in zip(data[2::3], data[3::3], data[4::3]):
        graph[a - 1].append((b - 1, w))
    seen = [False] * (N * 1024)  # 場所の番号 = 頂点 * 1024 + XOR
    seen[0] = True
    queue = [0]
    for s in queue:
        x = s % 1024
        for u, w in graph[s // 1024]:
            t = u * 1024 + (x ^ w)
            if not seen[t]:
                seen[t] = True
                queue.append(t)
    for x in range(1024):
        if seen[(N - 1) * 1024 + x]:
            print(x)
            return
    print(-1)


main()
```

計算量：O((N + M) × 1024)

## 間違えやすいところ

- 頂点だけで「見た」と判断すると、XOR が小さい道を見落とします。

## 覚えておきたいこと

道の途中の値が必要なら、**(頂点, 値) を1つの場所**にして探索する。
