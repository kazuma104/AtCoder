# ABC352 E - Clique Connect

[問題ページ](https://atcoder.jp/contests/abc352/tasks/abc352_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：全部つなぐ代わりに、一列につなぐ**

## 問題の要約

M 回の操作で、K_i 個の頂点の全部の組の間に、重み C_i の辺を張ります。最後のグラフの最小全域木の重みの合計を求めてください（つながらなければ −1）。

- N, M ≤ 2×10^5、K_i の合計 ≤ 4×10^5

## 考え方

全部の組に辺を張ると、`K²` 本になって多すぎます。

同じ重みの辺で全部の組をつなぐのと、`A_1 − A_2 − A_3 − …` と**一列に**つなぐのとでは、「重み C_i 以下の辺で、つながる範囲」が同じです。最小全域木の重みは、それだけで決まるので、K_i − 1 本の辺だけで十分です。

あとは、操作を C_i の小さい順に並べ、**クラスカル法**（UnionFind で、違うかたまりをつなぐ辺だけを使う）を行います。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4 3
3 3
1 2 3
2 2
1 2
3 4
1 3 4
```

出力
```text
9
```

重み 2（1−2）、3（2−3）、4（3−4）を使います。

## コード

```python
import sys
input = sys.stdin.readline


def main():
    N, M = map(int, input().split())
    operations = []
    for _ in range(M):
        _, c = map(int, input().split())
        operations.append((c, list(map(int, input().split()))))
    operations.sort(key=lambda x: x[0])
    parent = list(range(N + 1))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    rest = N - 1  # あと何本必要か
    total = 0
    for c, A in operations:
        a = find(A[0])
        for v in A[1:]:
            b = find(v)
            if a != b:
                parent[b] = a
                total += c
                rest -= 1
    print(total if rest == 0 else -1)


main()
```

計算量：O(M log M + K_i の合計 × log N)

## 間違えやすいところ

- K_i 個の全部の組を作ると、多いときは 200億本になります。

## 覚えておきたいこと

同じ重みの「全部の組の辺」は、**一列の辺**に置きかえてよい。
