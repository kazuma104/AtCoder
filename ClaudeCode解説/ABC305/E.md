# ABC305 E - Art Gallery on Graph

[問題ページ](https://atcoder.jp/contests/abc305/tasks/abc305_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：残りの体力が多い順に広げる**

## 問題の要約

グラフの頂点に K 人の警備員がいます。警備員 i は頂点 p_i から距離 h_i 以内を警備します。警備されている頂点を全部答えてください。

- N, M ≤ 2×10^5

## 考え方

頂点 v について、「警備員がそこに着いたときに残っている体力の最大」を `rest[v]` とします。`rest[v] ≥ 0` なら、警備されています。

隣の頂点へ進むと、体力が1減ります。**体力の多い頂点から順に**広げると、どの頂点も最初に着いたときが最大になります。

ダイクストラ法でもできますが、減り方がいつも1なので、体力ごとに頂点を入れる箱を用意して、大きい方から順に処理すれば、並べ替えも必要ありません。

## 小さい例で確認

入力
```text
5 5 2
1 2
2 3
2 4
3 5
1 5
1 1
5 2
```

出力
```text
4
1 2 3 5
```

頂点5から距離2以内は 5, 3, 1, 2 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, K = data[:3]
    graph = [[] for _ in range(N + 1)]
    pos = 3
    for _ in range(M):
        a, b = data[pos], data[pos + 1]
        pos += 2
        graph[a].append(b)
        graph[b].append(a)
    rest = [-1] * (N + 1)
    boxes = [[] for _ in range(N + 1)]  # 体力ごとの頂点
    for _ in range(K):
        p, h = data[pos], data[pos + 1]
        pos += 2
        rest[p] = h
        boxes[h].append(p)
    for h in range(N, 0, -1):
        for v in boxes[h]:
            if rest[v] != h:  # もっと良い体力で処理済み
                continue
            for u in graph[v]:
                if rest[u] < h - 1:
                    rest[u] = h - 1
                    boxes[h - 1].append(u)
    ans = [v for v in range(1, N + 1) if rest[v] >= 0]
    print(len(ans))
    print(*ans)


main()
```

計算量：O(N + M)

## 間違えやすいところ

- 警備員ごとに別々に探索すると、`K × (N + M)` で間に合いません。

## 覚えておきたいこと

何か所からも同時に広がるときは、**残りの多いものから順に**まとめて広げる。
