# ABC446 F - Reachable Set 2

[問題ページ](https://atcoder.jp/contests/abc446/tasks/abc446_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：頂点を番号順に加えながら、探索を続ける**

## 問題の要約

有向グラフから、いくつかの頂点を消して、「頂点 1 から行ける頂点が、ちょうど 1〜k」にします。k = 1〜N のそれぞれについて、消す頂点の最小の個数を求めてください（できなければ −1）。

- N, M ≤ 3×10^5

## 考え方

### できるかどうか

k より大きい頂点は通れないので、「1〜k だけを通って、1 から 1〜k の全部に行ける」ことが必要です。

k を 1 ずつ増やすと、行ける頂点は増えるだけです。だから、探索をやり直さずに**続け**ます。

- 行ける頂点から矢印の先を見るとき、番号が k 以下なら進む。k より大きければ、「後で使える」というしるしだけ付ける
- 頂点 k を加えたとき、しるしがあれば、そこから探索を続ける

行けた頂点の個数が k と同じなら、できます。

### 消す個数

できるとき、消さなければならないのは、「1〜k のどれかから矢印が出ている、k より大きい頂点」の全部です。頂点 v は、「入ってくる矢印の出発点の、最小の番号」が k 以下になったときから、v 自身が加わる（k = v になる）まで、数に入ります。

1〜k の全部に行けるときだけ使うので、しるしを付けた頂点の個数を数えれば、それが答えです。

## 小さい例で確認

入力
```text
4 4
1 2
1 4
2 3
3 4
```

出力
```text
2
2
1
0
```

k = 1 では、2 と 4 を消します。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    graph = [[] for _ in range(N + 1)]
    for i in range(2, 2 + 2 * M, 2):
        graph[data[i]].append(data[i + 1])
    mark = [False] * (N + 1)  # 行ける頂点から、矢印が来ている
    mark[1] = True
    waiting = 1  # しるしがあって、まだ番号が大きすぎる頂点の個数
    reached = 0
    out = []
    for k in range(1, N + 1):
        if mark[k]:
            waiting -= 1
            stack = [k]
            reached += 1
            while stack:
                v = stack.pop()
                for u in graph[v]:
                    if not mark[u]:
                        mark[u] = True
                        if u <= k:
                            reached += 1
                            stack.append(u)
                        else:
                            waiting += 1
        out.append(waiting if reached == k else -1)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N + M)

## 間違えやすいところ

- 番号が k 以下でも、まだ行けない頂点は、後で行けるようになることがあります。

## 覚えておきたいこと

「1〜k だけを使う」を全部の k で調べるときは、**探索を途中で止めておいて、続きから**行う。
