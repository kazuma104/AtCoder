# ABC392 E - Cables and Servers

[問題ページ](https://atcoder.jp/contests/abc392/tasks/abc392_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：あまったケーブルを、別のかたまりへつなぐ**

## 問題の要約

N 台のサーバーと M 本（≥ N − 1）のケーブルがあります。「ケーブルを1本選び、片方のはしを別のサーバーにつなぎかえる」を何回か行って、全部をつなげてください。最小の回数と、その方法を出力してください。

- N, M ≤ 2×10^5

## 考え方

つながった部分が C 個あるなら、1回の操作で減るのは多くても1個なので、最低 `C − 1` 回必要です。実際に、ちょうど C − 1 回でできます。

### あまったケーブル

UnionFind でケーブルを順に見て、両はしがもうつながっているケーブルは、なくてもつながりが変わらない「**あまり**」です。あまりは `M − (N − C)` 本で、M ≥ N − 1 なので `C − 1` 本以上あります。

### つなぎかえ

あまりのケーブル (a, b) の b 側を、**a と違うかたまり**のサーバーにつなぎかえます。すると、かたまりが1つ減ります。a と b の他のつながりは残っているので、元のかたまりは切れません。

違うかたまりを探すために、かたまりの代表を1つずつ入れたリストを持ちます。最後の1つを取り出し、それが a のかたまりなら、もう1つ取り出して使い、a のかたまりの代表はもどします。

## 小さい例で確認

入力
```text
4 5
1 1
1 2
2 1
3 4
4 4
```

出力
```text
1
1 1 4
```

答えは1つではありません。ケーブル 1 のはしを、3 か 4 につなぎます。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    parent = list(range(N + 1))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    extra = []  # あまったケーブル
    for i in range(1, M + 1):
        a, b = data[2 * i], data[2 * i + 1]
        x, y = find(a), find(b)
        if x == y:
            extra.append((i, a, b))
        else:
            parent[x] = y
    groups = [v for v in range(1, N + 1) if parent[v] == v]
    print(len(groups) - 1)
    out = []
    for i, a, b in extra:
        if len(groups) == 1:
            break
        r = find(a)
        x = groups.pop()
        if find(x) == r:
            y = groups.pop()
            groups.append(x)
            x = y
        out.append(f"{i} {b} {x}")
        parent[find(x)] = r
    if out:
        print("\n".join(out))


main()
```

計算量：O((N + M) log N)

## 間違えやすいところ

- あまりのケーブルがどのかたまりにあるかは、バラバラです。いつも「a と違うかたまり」を選びます。

## 覚えておきたいこと

つながりを増やす操作は、**輪になっているあまりの辺**を使う。回数は、かたまりの数 − 1。
