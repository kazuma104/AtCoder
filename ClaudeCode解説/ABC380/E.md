# ABC380 E - 1D Bucket Tool

[問題ページ](https://atcoder.jp/contests/abc380/tasks/abc380_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：同じ色の範囲を1つにまとめていく**

## 問題の要約

N 個のマスが1列に並び、最初はマス i が色 i です。「マス x とつながっている同じ色の部分を、全部色 c に塗る」「色 c のマスの個数を答える」を Q 回行ってください。

- N ≤ 5×10^5、Q ≤ 2×10^5

## 考え方

同じ色でつながった範囲は、いつも1つのまとまりとして塗られます。だから、一度つながった範囲が、また分かれることはありません。

**UnionFind** で範囲をまとめます。代表ごとに、左はし、右はし、色を持ちます。

色 c に塗るときは、

1. `個数[古い色]` から範囲の大きさを引き、`個数[c]` に足す
2. 左隣の範囲の色が c なら、つなぐ。右隣も同じ

これで、質問は `個数[c]` を見るだけです。

## 小さい例で確認

入力
```text
5 6
1 5 4
1 4 2
2 2
1 3 2
1 3 1
2 1
```

出力
```text
3
5
```

公式の例と同じです。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    parent = list(range(N + 2))
    left = list(range(N + 2))
    right = list(range(N + 2))
    color = list(range(N + 2))  # 0 と N+1 は、使わない色にしておく
    count = [1] * (N + 2)

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    out = []
    p = 2
    for _ in range(Q):
        if data[p] == 2:
            out.append(count[data[p + 1]])
            p += 2
            continue
        v, c = find(data[p + 1]), data[p + 2]
        p += 3
        size = right[v] - left[v] + 1
        count[color[v]] -= size
        count[c] += size
        color[v] = c
        a = find(left[v] - 1)
        if color[a] == c:
            parent[a] = v
            left[v] = left[a]
        b = find(right[v] + 1)
        if color[b] == c:
            parent[b] = v
            right[v] = right[b]
    print("\n".join(map(str, out)))


main()
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 塗った後に、両隣とつながるかどうかを必ず調べます。

## 覚えておきたいこと

「同じ色のつながり」は、**UnionFind で、はしと色を持つ**。
