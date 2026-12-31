# ABC481 F - Evil Shortest Path

[問題ページ](https://atcoder.jp/contests/abc481/tasks/abc481_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：同じスコアの頂点をまとめて、小さい順に広げる**

## 問題の要約

辺に 1〜9 の数字が書かれた有向グラフがあります。通った辺の数字をつなげてできる整数をスコアとします。頂点 1 からほかの全部の頂点への、スコアの最小を、998244353 で割った余りで求めてください。

- N, M ≤ 2×10^5

## 考え方

### 大小のくらべ方

0 がないので、**辺の本数が少ない方**が、桁数が少なく、必ず小さいです。本数が同じなら、先頭の桁から順にくらべます。

だから、**幅優先探索**で本数の少ない順に広げ、同じ本数の中では、スコアの小さい順に頂点を並べたいです。

### グループで広げる

「スコアがちょうど同じ頂点」を、1つの**グループ**にします。グループを、スコアの小さい順に取り出し、

- 数字 1 の辺で行ける、まだ決まっていない頂点を全部集めて、新しいグループにする
- 数字 2, 3, …, 9 についても、順に同じことをする

新しいグループのスコアは `（前のスコア） × 10 + （数字）` です。前のグループが小さい順なら、新しいグループも、小さい順に並びます。

頂点は、最初に入ったグループで決まります。スコアは、余りだけを計算します。

## 小さい例で確認

入力
```text
4 5
1 2 2
1 3 1
2 4 1
3 4 3
1 4 9
```

出力
```text
2
1
9
```

頂点 4 へは、1 本で 9 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    MOD = 998244353
    N, M = data[0], data[1]
    graph = [[] for _ in range(N + 1)]
    for i in range(2, 2 + 3 * M, 3):
        graph[data[i]].append((data[i + 1], data[i + 2]))
    score = [-1] * (N + 1)
    score[1] = 0
    groups = [[1]]
    for group in groups:
        boxes = [[] for _ in range(10)]
        for v in group:
            for u, c in graph[v]:
                if score[u] < 0:
                    boxes[c].append(u)
        base = score[group[0]] * 10
        for c in range(1, 10):
            new = []
            for u in boxes[c]:
                if score[u] < 0:
                    score[u] = (base + c) % MOD
                    new.append(u)
            if new:
                groups.append(new)
    print("\n".join(map(str, score[2:])))


main()
```

計算量：O(N + M)

## 間違えやすいところ

- 同じスコアの頂点を別々に広げると、後の頂点の方がよい辺を持っているとき、間違えます。

## 覚えておきたいこと

「つなげた数の最小」は、**桁数が先、次に前の桁から**。同じ値の頂点は、まとめて広げる。
