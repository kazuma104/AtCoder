# ABC437 E - Sort Arrays

[問題ページ](https://atcoder.jp/contests/abc437/tasks/abc437_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：同じ数列は同じ頂点にまとめた木を、小さい順にたどる**

## 問題の要約

A_0 は空の数列で、A_i は、A_{x_i} の最後に y_i を加えた数列です。A_1, …, A_N を辞書順（同じなら番号の小さい順）に並べたときの、番号の列を求めてください。

- N ≤ 3×10^5

## 考え方

数列をそのまま作ると、長くなりすぎます。

数列を**木**（トライ木）の頂点と考えます。A_i の頂点は、A_{x_i} の頂点の、「y_i」という子です。違う番号でも、同じ数列なら同じ頂点にします。`(親の頂点, y)` から頂点への辞書を使えば、すぐに分かります。

辞書順は、この木を、**子を y の小さい順に、親を先に**たどる順（行きがけ順）と同じです。頂点ごとに、そこに来た番号を（小さい順に）並べておき、たどりながら出力します。

子の並べ替えは、先に全部の番号を y の順に並べておき、その順に子を加えれば、1回の並べ替えで済みます。

## 小さい例で確認

入力
```text
5
0 3
0 1
2 5
0 3
1 2
```

出力
```text
2 3 1 4 5
```

数列は順に (3), (1), (1,5), (3), (3,2) です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    node = [0] * (N + 1)  # 番号 -> 頂点
    number = {}
    names = [[]]  # 頂点 -> そこに来た番号
    children = []  # (y, 親, 頂点)
    for i in range(1, N + 1):
        p, y = node[data[2 * i - 1]], data[2 * i]
        key = p << 30 | y
        v = number.get(key, -1)
        if v < 0:
            v = number[key] = len(names)
            names.append([])
            children.append((y, p, v))
        node[i] = v
        names[v].append(i)
    go = [[] for _ in names]
    children.sort(reverse=True)  # スタックに積むので、大きい順
    for y, p, v in children:
        go[p].append(v)
    ans = []
    stack = [0]
    while stack:
        v = stack.pop()
        ans += names[v]
        stack += go[v]
    print(*ans)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 同じ数列が、違う親の番号から作られることがあります。頂点でまとめないと、順番をまちがえます。

## 覚えておきたいこと

「前の数列に1つ加える」列の辞書順は、**トライ木の行きがけ順**。
