# ABC453 G - Copy Query

[問題ページ](https://atcoder.jp/contests/abc453/tasks/abc453_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：変わった所だけを新しく作る木**

## 問題の要約

長さ M の数列が N 個あります（最初は全部 0）。「数列 X を、数列 Y の中身で上書きする」「数列 X の Y 番目を Z にする」「数列 X の L〜R 番目の合計を答える」を Q 回行ってください。

- N, M, Q ≤ 2×10^5

## 考え方

数列をそのままコピーすると、1回に M 個の作業がかかります。

合計を持つ**セグメント木**を、「前のものを壊さずに、新しいものを作る」形にします（**永続セグメント木**）。

- 1か所を変えるときは、根からその場所までの、約 18 個の頂点だけを**新しく作り**、ほかの部分は、前の木の頂点をそのまま使う
- もとの頂点は変えないので、いくつもの数列が、同じ頂点を一緒に使っていてもよい

すると、数列のコピーは「**根の番号をコピーするだけ**」になります。

頂点 0 を「全部 0 の区間」とし、左右の子も 0 にしておくと、最初の木を作る必要もありません。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2 3 5
2 1 2 5
1 2 1
2 1 2 7
3 1 1 3
3 2 1 3
```

出力
```text
7
5
```

数列 2 は、コピーした後の数列 1 の変更に影響されません。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, Q = data[0], data[1], data[2]
    height = M.bit_length()
    left, right, total = [0], [0], [0]
    root = [0] * (N + 1)

    def change(v, i, z):  # 木 v の i 番目を z にした、新しい木の根
        path = []
        for h in range(height - 1, -1, -1):
            path.append(v)
            v = right[v] if i >> h & 1 else left[v]
        new = len(total)
        left.append(0)
        right.append(0)
        total.append(z)
        for h in range(height):
            v = path.pop()
            if i >> h & 1:
                a, b = left[v], new
            else:
                a, b = new, right[v]
            new = len(total)
            left.append(a)
            right.append(b)
            total.append(total[a] + total[b])
        return new

    def ask(v, n):  # 先頭から n 個の合計
        s = 0
        for h in range(height - 1, -1, -1):
            if n >> h & 1:
                s += total[left[v]]
                v = right[v]
            else:
                v = left[v]
        return s

    out = []
    p = 3
    for _ in range(Q):
        kind, x, y = data[p], data[p + 1], data[p + 2]
        p += 3
        if kind == 1:
            root[x] = root[y]
        elif kind == 2:
            root[x] = change(root[x], y - 1, data[p])
            p += 1
        else:
            r = data[p]
            p += 1
            out.append(ask(root[x], r) - ask(root[x], y - 1))
    print("\n".join(map(str, out)))


main()
```

計算量：O(Q log M)

## 間違えやすいところ

- 前からある頂点の値を書きかえると、同じ頂点を使っているほかの数列も変わってしまいます。

## 覚えておきたいこと

「まるごとコピー」がある問題は、**永続データ構造**。根の番号だけをコピーする。
