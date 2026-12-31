# ABC378 F - Add One Edge 2

[問題ページ](https://atcoder.jp/contests/abc378/tasks/abc378_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：次数3のかたまりのまわりの、次数2の頂点**

## 問題の要約

木に辺を1本加えると、閉路が1つできます。閉路の頂点の次数が全部 3 になるような、辺の加え方は何通りですか（同じ辺を2本にはしない）。

- N ≤ 2×10^5

## 考え方

u と v をつなぐ辺を加えると、u と v の次数が1増え、木の上の u から v までの道が閉路になります。だから、元の木で、

- u と v は次数 2
- 道の途中の頂点は、全部次数 3

でなければなりません。隣同士の u と v は、同じ辺が2本になるのでだめです。だから、途中に次数 3 の頂点が1つ以上あります。

次数 3 の頂点だけで、つながった**かたまり**を作ります。かたまりに隣り合う次数 2 の頂点が c 個あれば、その中のどの2つを選んでもよいので、`c (c − 1) / 2` 通りです。

全部のかたまりについて合計します。木なので、同じ組が2つのかたまりで数えられることはありません。

## 小さい例で確認

入力
```text
6
1 2
2 3
3 4
4 5
3 6
```

出力
```text
1
```

頂点 3 が次数 3 で、隣の次数 2 の頂点は 2 と 4 です。

## コード

```python
import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)
degree = [len(g) for g in graph]
seen = [False] * (N + 1)
ans = 0
for s in range(1, N + 1):
    if degree[s] != 3 or seen[s]:
        continue
    seen[s] = True
    queue = [s]
    count = 0  # 隣り合う次数 2 の頂点
    for v in queue:
        for u in graph[v]:
            if degree[u] == 2:
                count += 1
            elif degree[u] == 3 and not seen[u]:
                seen[u] = True
                queue.append(u)
    ans += count * (count - 1) // 2
print(ans)
```

計算量：O(N)

## 間違えやすいところ

- 次数が増えるのは、両はしの2つだけです。途中の頂点は、元から次数 3 でなければなりません。

## 覚えておきたいこと

条件を満たす頂点だけの**かたまり**を作り、まわりの頂点の組を数える。
