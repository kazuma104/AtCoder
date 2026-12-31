# ABC355 F - MST Query

[問題ページ](https://atcoder.jp/contests/abc355/tasks/abc355_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：重みが10種類なので、UnionFind も10個**

## 問題の要約

N 頂点の木（重みは 1〜10）に、辺を1本ずつ加えていきます。加えるたびに、最小全域木の重みの合計を答えてください。

- N, Q ≤ 2×10^5

## 考え方

重みが 1〜10 しかないことを使います。

「重みが k 以下の辺だけ」でつないだときの、かたまりの個数を `c_k` とします。最小全域木では、重みが k より大きい辺を、ちょうど `c_k − 1` 本使わなければなりません。

だから、重みの合計は、

```
（k = 0 〜 9 についての c_k − 1 の合計）
```

です（重み w の辺は、k = 0 〜 w−1 の w 回数えられる）。

k ごとに **UnionFind** を持ち、重み w の辺を加えるときは、k = w 〜 9 の UnionFind でつなぎます。つながったら、合計が1減ります。

k の小さい方でもうつながっていれば、大きい方でもつながっているので、そこで止められます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4 4
1 2 6
2 3 5
2 4 4
1 3 3
1 2 3
1 4 10
3 4 1
```

出力
```text
12
10
10
7
```

最初の追加で、重み 6 の辺がいらなくなります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    parents = [list(range(N + 1)) for _ in range(10)]
    total = 10 * (N - 1)
    out = []
    for q in range(N - 1 + Q):
        a, b, w = data[2 + 3 * q:5 + 3 * q]
        for k in range(w, 10):
            parent = parents[k]
            x, y = a, b
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            while parent[y] != y:
                parent[y] = parent[parent[y]]
                y = parent[y]
            if x == y:  # これより大きい k でも、もうつながっている
                break
            parent[x] = y
            total -= 1
        if q >= N - 1:
            out.append(total)
    print("\n".join(map(str, out)))


main()
```

計算量：O(10 (N + Q) log N)

## 間違えやすいところ

- 最小全域木を毎回作り直すと、間に合いません。

## 覚えておきたいこと

重みの種類が少ないときは、**「重み k 以下でつなぐ」UnionFind** を種類の数だけ持つ。
