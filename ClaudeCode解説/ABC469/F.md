# ABC469 F - GCD Maximum Spanning Tree

[問題ページ](https://atcoder.jp/contests/abc469/tasks/abc469_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：大きい公約数から順に、倍数をつなぐ**

## 問題の要約

N 個の違う正の整数 A_i があり、頂点 i と j の辺の重みは、A_i と A_j の最大公約数です。全域木の重みの合計の、最大を求めてください。

- N ≤ 2×10^5、A_i ≤ 10^6

## 考え方

重みの最大の全域木は、**重い辺から順に**、別々のグループをつなぐときだけ使えば作れます（クラスカル法）。

g = 10^6, …, 2, 1 の順に、「A の中の **g の倍数**」を全部つなぎます。

g の倍数同士の最大公約数は、g か、もっと大きい数です。もっと大きいなら、前の回でもうつながっています。だから、新しくつながるのは、最大公約数がちょうど g の辺です。つながった回数 × g を足します。

g の倍数を調べる回数は、`10^6/1 + 10^6/2 + …` で約 1400 万回です。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4
2 3 4 6
```

出力
```text
7
```

gcd(3, 6) = 3、gcd(2, 4) = 2、gcd(2, 6) = 2 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    top = max(data[1:])
    exist = bytearray(top + 1)
    for a in data[1:]:
        exist[a] = 1
    parent = list(range(top + 1))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    ans = 0
    for g in range(top, 0, -1):
        first = 0  # 1 つ目の倍数のグループ
        for x in range(g, top + 1, g):
            if exist[x]:
                y = find(x)
                if first == 0:
                    first = y
                elif first != y:
                    parent[y] = first
                    ans += g
    print(ans)


main()
```

計算量：O(A の最大 × log)

## 間違えやすいところ

- 全部の組の辺を作ると、200 億本になってしまいます。

## 覚えておきたいこと

最大公約数の問題は、**g の大きい順に、g の倍数をまとめて**調べる。
