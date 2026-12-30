# ABC401 E - Reachable Set

[問題ページ](https://atcoder.jp/contests/abc401/tasks/abc401_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：頂点を順に加えて、外側の隣の数を数える**

## 問題の要約

グラフから頂点をいくつか消して、「頂点 1 から行ける頂点が、ちょうど 1〜k」となるようにします。`k = 1, …, N` ごとに、消す頂点の最小の数を求めてください（できなければ −1）。

- N ≤ 2×10^5、M ≤ 3×10^5

## 考え方

### できるかどうか

1〜k の頂点は消せません。だから、1〜k とその間の辺だけで、全部がつながっている必要があります。k を1つずつ増やしながら、**UnionFind** でつなぎ、つながった部分の数が1つなら、できます。

### 消す数

k より大きい頂点で、1〜k のどれかと隣り合っているものは、必ず消さなければなりません。それだけ消せば十分です。

「1〜k の隣にある、k より大きい頂点」の個数は、k が増えるたびに、

- 頂点 k が数に入っていたら、1 減らす
- k の隣で、k より大きく、まだ数えていない頂点を、数に入れる

と直せます。

## 小さい例で確認

入力
```text
6 7
1 2
1 5
2 3
2 5
3 4
3 5
4 6
```

出力
```text
2
2
2
2
1
0
```

k = 1 では 2 と 5 を消します。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    bigger = [[] for _ in range(N + 1)]  # 自分より大きい隣
    smaller = [[] for _ in range(N + 1)]
    for u, v in zip(data[2::2], data[3::2]):
        bigger[u].append(v)
        smaller[v].append(u)
    parent = list(range(N + 1))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    groups = 0
    outside = 0
    counted = [False] * (N + 1)
    for k in range(1, N + 1):
        groups += 1
        for u in smaller[k]:
            u = find(u)
            if u != k:
                parent[u] = k
                groups -= 1
        if counted[k]:
            outside -= 1
        for u in bigger[k]:
            if not counted[u]:
                counted[u] = True
                outside += 1
        print(outside if groups == 1 else -1)


main()
```

計算量：O((N + M) log N)

## 間違えやすいところ

- 1〜k がつながっていないときは、外側の頂点を通ればつながっていても −1 です。

## 覚えておきたいこと

「1〜k について」の問題は、**1つずつ加えて、変わった分だけ直す**。
