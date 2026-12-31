# ABC014 D - 閉路

[問題ページ](https://atcoder.jp/contests/abc014/tasks/abc014_4) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：最小共通祖先（LCA）**

## 問題の要約

N 頂点の木があります。辺 (a, b) を1本追加したときにできる閉路の長さを、Q 個の (a, b) について答えてください。

- N, Q ≤ 10^5

## 考え方

### 閉路の長さ

木では、2点を結ぶ道は1通りしかありません。そこに辺 (a, b) を足すと、その道とつながって閉路になります。

```
閉路の長さ = a と b の距離 + 1
```

### 2点の距離

頂点1を一番上（根）として、各頂点の深さを調べます。a と b から上へたどって、最初に合流する頂点を**最小共通祖先（LCA）**といいます。

```
距離 = 深さ[a] + 深さ[b] − 2 × 深さ[LCA]
```

### LCA を速く求める（ダブリング）

1つずつ上ると、縦に長い木で遅くなります。そこで「**2^k 個上の祖先**」を先に全部計算しておきます。4個上は「2個上の、さらに2個上」なので、小さい k から順に作れます。

1. 深い方を上げて、深さをそろえる
2. 同じ頂点なら、それが LCA
3. 違うなら、大きい k から順に「上げても**まだ違う**なら上げる」を繰り返す
4. 最後に1つ上が LCA

## 小さい例で確認

入力
```text
4
1 2
1 3
3 4
1
2 4
```

出力
```text
4
```

2 → 1 → 3 → 4 で距離は3です。辺 (2, 4) を足すと、長さ4の閉路になります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    pos = 1
    for _ in range(N - 1):
        x, y = data[pos], data[pos + 1]
        graph[x].append(y)
        graph[y].append(x)
        pos += 2

    # 根(頂点1)から順に、深さと親を調べる。根の親は 0 とする
    depth = [0] * (N + 1)
    parent = [0] * (N + 1)
    order = [1]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                depth[u] = depth[v] + 1
                order.append(u)

    # up[k][v] = v の 2^k 個上の祖先
    up = [parent]
    for _ in range(N.bit_length()):
        last = up[-1]
        up.append([last[p] for p in last])

    Q = data[pos]
    pos += 1
    out = []
    for _ in range(Q):
        a, b = data[pos], data[pos + 1]
        pos += 2
        x, y = a, b
        if depth[x] < depth[y]:
            x, y = y, x
        gap = depth[x] - depth[y]  # 深さをそろえる
        k = 0
        while gap:
            if gap & 1:
                x = up[k][x]
            gap >>= 1
            k += 1
        if x != y:
            for table in reversed(up):
                if table[x] != table[y]:
                    x, y = table[x], table[y]
            x = parent[x]
        out.append(depth[a] + depth[b] - 2 * depth[x] + 1)
    print("\n".join(map(str, out)))


main()
```

計算量：O((N + Q) log N)

## 間違えやすいところ

- 質問ごとに BFS をすると N × Q = 10^10 回になり、間に合いません。
- 木を再帰でたどると、深い木で再帰の上限を超えることがあります。ここではリストを使って上から順に調べています。
- 最後の +1（追加した辺の分）を忘れないようにします。

## 覚えておきたいこと

木の2点間の距離は**深さと LCA**で求める。
