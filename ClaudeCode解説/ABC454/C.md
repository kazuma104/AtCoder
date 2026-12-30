# ABC454 C - Straw Millionaire

[問題ページ](https://atcoder.jp/contests/abc454/tasks/abc454_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：交換できるものを矢印にして、たどる**

## 問題の要約

最初はアイテム 1 だけを持っています。友達 i は、アイテム A_i を B_i と交換してくれます。手に入れることのできるアイテムの種類の数を求めてください。

- N, M ≤ 3×10^5

## 考え方

アイテムを頂点、友達 i を矢印 `A_i → B_i` と考えます。手に入るのは、頂点 1 から矢印をたどって行ける頂点です。

交換すると、前のアイテムはなくなりますが、「種類ごとに、手に入れられるか」を別々に考えればよいので、関係ありません。

1 から探索して、着いた頂点の個数を数えます。

## 小さい例で確認

入力
```text
4 3
1 2
2 3
4 1
```

出力
```text
3
```

1 → 2 → 3 です。4 は手に入りません。

## コード

```python
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
N, M = data[0], data[1]
graph = [[] for _ in range(N + 1)]
for i in range(2, 2 + 2 * M, 2):
    graph[data[i]].append(data[i + 1])
seen = [False] * (N + 1)
seen[1] = True
order = [1]
for v in order:
    for u in graph[v]:
        if not seen[u]:
            seen[u] = True
            order.append(u)
print(len(order))
```

計算量：O(N + M)

## 間違えやすいところ

- 矢印には向きがあります。逆の交換はできません。

## 覚えておきたいこと

「交換をくり返して手に入るもの」は、**グラフで行ける頂点**。
