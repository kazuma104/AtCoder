# ABC420 E - Reachability Query

[問題ページ](https://atcoder.jp/contests/abc420/tasks/abc420_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：つながった部分ごとに、黒の個数を持つ**

## 問題の要約

最初は辺がなく、全部の頂点が白です。「辺を加える」「頂点の色を反転する」「頂点 v から黒い頂点へ行けるか答える」を Q 回行ってください。

- N ≤ 2×10^5、Q ≤ 6×10^5

## 考え方

「v から黒い頂点へ行ける」のは、v を含むつながった部分に、黒い頂点が1つ以上あるときです。

**UnionFind** でつながった部分を管理し、代表の頂点に「**黒い頂点の個数**」を持たせます。

- 辺を加える：違う部分なら、まとめて、個数を足す
- 色を反転する：代表の個数を 1 増やすか、1 減らす
- 質問：代表の個数が 1 以上か調べる

## 小さい例で確認

入力
```text
5 8
2 1
1 1 2
3 2
3 4
1 4 5
1 2 5
2 1
3 4
```

出力
```text
Yes
No
No
```

最後は、1 が白にもどったので、黒はありません。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    parent = list(range(N + 1))
    size = [1] * (N + 1)
    black = [0] * (N + 1)  # つながった部分の、黒の個数
    color = [0] * (N + 1)

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    out = []
    p = 2
    for _ in range(Q):
        kind = data[p]
        v = find(data[p + 1])
        if kind == 1:
            u = find(data[p + 2])
            p += 3
            if u != v:
                if size[u] < size[v]:
                    u, v = v, u
                parent[v] = u
                size[u] += size[v]
                black[u] += black[v]
        elif kind == 2:
            x = data[p + 1]
            p += 2
            black[v] += -1 if color[x] else 1
            color[x] ^= 1
        else:
            p += 2
            out.append("Yes" if black[v] else "No")
    print("\n".join(out))


main()
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 頂点の色は、代表ではなく、頂点ごとに持ちます。

## 覚えておきたいこと

つながった部分の性質は、**UnionFind の代表に個数を持たせる**。
