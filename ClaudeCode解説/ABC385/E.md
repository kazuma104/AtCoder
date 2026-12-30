# ABC385 E - Snowflake Tree

[問題ページ](https://atcoder.jp/contests/abc385/tasks/abc385_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：中心を決めて、隣の頂点を次数の順に見る**

## 問題の要約

「ユ木」とは、中心の頂点に x 個の頂点がつながり、そのそれぞれに y 個の葉が付いた木です（x, y ≥ 1）。N 頂点の木から頂点を消してユ木を作るとき、消す頂点の最小の数を求めてください。

- N ≤ 3×10^5

## 考え方

残す頂点の数 `1 + x + xy` を最大にします。

中心 c を全部試します。隣の頂点 v には、c 以外に `（v の次数） − 1` 個の頂点がつながっています。これが y 以上の隣だけを使えます。

隣の頂点の `次数 − 1` を、**大きい順**に並べます。x 個使うなら、大きい方から x 個を選び、y は x 番目の値にするのが一番よいです。

```
1 + x × (1 + （x 番目に大きい値）)
```

を、全部の x について計算します。並べ替えの合計は、次数の合計（2N）くらいなので、間に合います。

## 小さい例で確認

入力
```text
8
1 3
2 3
3 4
4 5
5 6
5 7
4 8
```

出力
```text
1
```

中心を 4、x = 2（3 と 5）、y = 2 とすると、7 頂点残ります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    around = [[] for _ in range(N + 1)]
    for u, v in zip(data[1::2], data[2::2]):
        around[u].append(v)
        around[v].append(u)
    degree = [len(a) for a in around]
    best = 0
    for c in range(1, N + 1):
        sizes = sorted([degree[v] for v in around[c]], reverse=True)
        for x, d in enumerate(sizes, 1):
            if d >= 2:  # y = d - 1 は 1 以上
                best = max(best, 1 + x * d)
    print(N - best)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- y は 1 以上でなければならないので、葉の隣は使えません。

## 覚えておきたいこと

2つの数 x, y を決める問題は、**大きい順に並べて x を増やす**と、y が決まる。
