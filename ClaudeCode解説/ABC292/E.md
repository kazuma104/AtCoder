# ABC292 E - Transitivity

[問題ページ](https://atcoder.jp/contests/abc292/tasks/abc292_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行ける所には、全部矢印を付ける**

## 問題の要約

有向グラフに矢印を足して、「a → b と b → c があれば a → c もある」が、いつも成り立つようにします。足す本数の最小値を求めてください。

- N, M ≤ 2000

## 考え方

a → b → c とたどれるなら a → c が必要です。これを繰り返すと、**a から何回か進んで行ける頂点には、全部直接の矢印が必要**になります。

逆に、行ける頂点の全部に矢印があれば、条件を満たします。

だから、

```
答え = （それぞれの頂点から行ける、ほかの頂点の個数の合計） − M
```

です。頂点ごとに探索すればよく、`N × (N + M)` = 800万回くらいです。

## 小さい例で確認

入力
```text
4 3
2 4
3 1
4 3
```

出力
```text
3
```

2 → 4 → 3 → 1 なので、2→3, 2→1, 4→1 を足します。

## コード

```python
import sys
input = sys.stdin.readline


def main():
    N, M = map(int, input().split())
    graph = [[] for _ in range(N)]
    for _ in range(M):
        u, v = map(int, input().split())
        graph[u - 1].append(v - 1)
    ans = -M
    for s in range(N):
        seen = [False] * N
        seen[s] = True
        queue = [s]
        for v in queue:
            for u in graph[v]:
                if not seen[u]:
                    seen[u] = True
                    queue.append(u)
        ans += len(queue) - 1
    print(ans)


main()
```

計算量：O(N(N + M))

## 間違えやすいところ

- 自分自身にもどってくる場合でも、自分への矢印は必要ありません。

## 覚えておきたいこと

「a→b→c なら a→c」を満たすのは、**行ける所全部に矢印がある**とき。
