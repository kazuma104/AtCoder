# ABC302 F - Merge Set

[問題ページ](https://atcoder.jp/contests/abc302/tasks/abc302_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：数と集合を交互に進む**

## 問題の要約

1〜M の数の集合が N 個あります。「共通の数を持つ2つの集合を1つに合わせる」操作で、1 と M の両方を含む集合を作ります。最小の操作回数を求めてください（無理なら −1）。

- 要素の合計 ≤ 5×10^5

## 考え方

1 を含む集合から始めて、共通の数を持つ集合を次々に合わせ、M を含む集合まで行きます。k 個の集合を使えば、操作は `k − 1` 回です。

### グラフにする

「数」と「集合」を両方とも頂点にして、数 x が集合 S に入っていれば、x と S を辺で結びます。1 から M への最短の道は、

```
1 → 集合 → 数 → 集合 → … → 集合 → M
```

となり、辺が `2k` 本なら、集合を k 個使っています。だから、答えは `距離 ÷ 2 − 1` です。

集合同士を直接結ぶと辺が多くなりすぎますが、数を頂点にすれば、辺は要素の合計だけで済みます。

## 小さい例で確認

入力
```text
3 5
2
1 2
2
2 3
3
3 4 5
```

出力
```text
2
```

3つの集合を全部合わせます。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    # 1〜M は数、M+1〜M+N は集合
    graph = [[] for _ in range(N + M + 1)]
    pos = 2
    for i in range(M + 1, M + N + 1):
        count = data[pos]
        graph[i] = data[pos + 1:pos + 1 + count]
        pos += 1 + count
        for x in graph[i]:
            graph[x].append(i)
    dist = [-1] * (N + M + 1)
    dist[1] = 0
    queue = [1]
    for v in queue:
        for u in graph[v]:
            if dist[u] < 0:
                dist[u] = dist[v] + 1
                queue.append(u)
    print(dist[M] // 2 - 1 if dist[M] > 0 else -1)


main()
```

計算量：O(N + M + 要素の合計)

## 間違えやすいところ

- 1 と M が最初から同じ集合にあれば、0 回です。

## 覚えておきたいこと

「共通のものを持つ」つながりは、**共通のもの自体を頂点**にすると、辺が少なくなる。
