# ABC270 F - Transportation

[問題ページ](https://atcoder.jp/contests/abc270/tasks/abc270_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：空港と港を頂点にして最小全域木**

## 問題の要約

N 個の島を、空港（島 i は X_i 円）、港（Y_i 円）、道路（島 A と B を結ぶ、Z 円）で全部つなげます。空港のある島同士、港のある島同士は行き来できます。最小の費用を求めてください。

- N, M ≤ 2×10^5

## 考え方

「空」と「海」という**仮の頂点**を作ります。

- 島 i に空港を作る → 島 i と「空」を X_i 円の辺で結ぶ
- 島 i に港を作る → 島 i と「海」を Y_i 円の辺で結ぶ

すると、「全部つなげる最小の費用」は**最小全域木**です。

ただし、空港を全く使わないこともあります。そのとき「空」の頂点は、つながっている必要がありません。だから、

- 空も海も使う
- 空だけ使う
- 海だけ使う
- どちらも使わない

の**4通り**で、それぞれ最小全域木を求めて、一番安いものを選びます。つながらない場合は除きます。

最小全域木は**クラスカル法**（安い辺から、つながっていないものを結ぶ）で求めます。並べ替えは1回だけで済みます。

## 小さい例で確認

入力
```text
3 1
2 9 3
9 1 9
1 2 4
```

出力
```text
9
```

島1, 3に空港（2+3）、1-2 に道路（4）で 9 円です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    edges = []  # (費用, 頂点, 頂点, 種類)
    for i in range(N):
        edges.append((data[2 + i], i, N, 1))  # 空
        edges.append((data[2 + N + i], i, N + 1, 2))  # 海
    for i in range(2 + 2 * N, 2 + 2 * N + 3 * M, 3):
        edges.append((data[i + 2], data[i] - 1, data[i + 1] - 1, 0))
    edges.sort()

    best = 10**18
    for use in range(4):  # 1 のビットが空、2 のビットが海
        rest = N - 1 + bin(use).count("1")  # 必要な辺の数
        parent = list(range(N + 2))
        total = 0
        for cost, a, b, kind in edges:
            if kind and not use & kind:
                continue
            while parent[a] != a:
                parent[a] = parent[parent[a]]
                a = parent[a]
            while parent[b] != b:
                parent[b] = parent[parent[b]]
                b = parent[b]
            if a != b:
                parent[a] = b
                total += cost
                rest -= 1
                if rest == 0:
                    best = min(best, total)
                    break
    print(best)


main()
```

計算量：O((N + M) log(N + M))

## 間違えやすいところ

- 「空」や「海」を必ず入れると、使わないのに費用がかかることがあります。

## 覚えておきたいこと

「持っているもの同士がつながる」は、**仮の頂点**と結ぶ辺にする。使うかどうかは全部試す。
