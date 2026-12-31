# ABC417 E - A Path in A Dictionary

[問題ページ](https://atcoder.jp/contests/abc417/tasks/abc417_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：番号の小さい頂点から進む、深さ優先探索**

## 問題の要約

つながったグラフで、頂点 X から Y への、同じ頂点を通らない道のうち、辞書順で一番小さいものを求めてください（N の合計は 1000、M の合計は 5×10^4 以下）。

## 考え方

辞書順で一番小さくするには、いつも「一番番号の小さい隣」へ進みたいです。

X から、隣を**番号の小さい順**に試す深さ優先探索をします。Y に着いたら、そのときに通っている道が答えです。

行き止まりになった頂点は、もどった後も「見た」印を消しません。その頂点から行ける所は、もう全部調べて Y がなかった（あっても、今の道の頂点を通らないと行けない）からです。だから、1つの頂点を1回だけ調べれば済みます。

## 小さい例で確認

入力
```text
1
6 10 3 5
1 2
1 3
1 5
1 6
2 4
2 5
2 6
3 4
3 5
5 6
```

出力
```text
3 1 2 5
```

3 → 1 → 2 → 4 は行き止まり（3 は通った）なので、2 から 5 へ進みます。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        N, M, X, Y = data[p:p + 4]
        p += 4
        graph = [[] for _ in range(N + 1)]
        for i in range(p, p + 2 * M, 2):
            graph[data[i]].append(data[i + 1])
            graph[data[i + 1]].append(data[i])
        p += 2 * M
        for g in graph:
            g.sort()
        seen = [False] * (N + 1)
        seen[X] = True
        path = [X]
        place = [0] * (N + 1)  # 次に試す隣の番号
        while path[-1] != Y:
            v = path[-1]
            if place[v] == len(graph[v]):
                path.pop()  # 行き止まり
                continue
            u = graph[v][place[v]]
            place[v] += 1
            if not seen[u]:
                seen[u] = True
                path.append(u)
        print(*path)


main()
```

計算量：O(N + M log M)

## 間違えやすいところ

- 再帰で書くと、深くなりすぎることがあります。

## 覚えておきたいこと

辞書順の最小の道は、**番号の小さい順の深さ優先探索**。
