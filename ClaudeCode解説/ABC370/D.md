# ABC370 D - Cross Explosion

[問題ページ](https://atcoder.jp/contests/abc370/tasks/abc370_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：なくなった壁を飛ばして、次の壁を見つける**

## 問題の要約

H×W のマスの全部に壁があります。爆弾を置くと、そこに壁があればその壁を、なければ上下左右の一番近い壁をそれぞれ壊します。Q 個の爆弾の後、残っている壁の個数を求めてください。

- H×W ≤ 4×10^5、Q ≤ 2×10^5

## 考え方

「壊れた壁を飛ばして、次の壁へ行く」ために、4つの方向それぞれに、`next[マス]` = 「そのマス以上（自分を含む）で、その方向の最初の壁」を持ちます。

最初は、どのマスも自分自身です。壁を壊したら、`next[マス]` を隣のマスに変えます。

たどるときに、通ったマスの next をまとめて先につなぎ直しておけば（**UnionFind の道の圧縮**と同じ）、ほとんど一定の時間で見つかります。

まわりに「壊れない印のマス」を1列ずつ置いて、外に出ないようにします。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2 4 3
1 2
1 2
1 3
```

出力
```text
2
```

公式の例と同じです。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W, Q = data[:3]
    w = W + 2
    size = (H + 2) * w
    steps = (1, -1, w, -w)
    nexts = [list(range(size)) for _ in range(4)]
    alive = [False] * size
    for i in range(1, H + 1):
        for j in range(1, W + 1):
            alive[i * w + j] = True
    rest = H * W

    def destroy(v):
        nonlocal rest
        alive[v] = False
        rest -= 1
        for k in range(4):
            nexts[k][v] = v + steps[k]

    for q in range(3, 3 + 2 * Q, 2):
        v = data[q] * w + data[q + 1]
        if alive[v]:
            destroy(v)
            continue
        found = []
        for nxt in nexts:
            u = v
            while nxt[u] != u:
                nxt[u] = nxt[nxt[u]]
                u = nxt[u]
            if alive[u]:
                found.append(u)
        for u in found:
            destroy(u)
    print(rest)


main()
```

計算量：O((HW + Q) log(HW))

## 間違えやすいところ

- 4つの壁は同時に壊します。1つ壊した後で次を探しても、方向が違うので結果は同じです。

## 覚えておきたいこと

「消えたものを飛ばして次を探す」は、**UnionFind のような next の圧縮**。
