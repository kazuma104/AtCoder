# ABC413 G - Big Banned Grid

[問題ページ](https://atcoder.jp/contests/abc413/tasks/abc413_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：障害物が、辺から辺までつながっているか**

## 問題の要約

H×W のマスに K 個の障害物があります。左上から右下へ、上下左右の移動で行けるか判定してください。

- H, W, K ≤ 2×10^5

## 考え方

マスは 4×10^10 個もあるので、マスを探索することはできません。逆に、**障害物の方**を考えます。

左上から右下へ行けないのは、障害物が「壁」のようにつながって、2つを分けているときです。ななめに並んだ障害物の間は、上下左右の移動では通れないので、障害物は**ななめも含めた8方向**でつながっていると考えます。

壁が左上と右下を分けるのは、壁の両はしが、

- **上の辺か右の辺**（1行目、または W 列目）
- **左の辺か下の辺**（1列目、または H 行目）

に着いているときです。

障害物を番号で持ち、辞書で隣の8マスの障害物を探して、**UnionFind** でつなぎます。「上か右」「左か下」の2つの仮の点も用意し、その2つがつながったら `No` です。

調べるのは、K 個の障害物のまわりだけです。

## 小さい例で確認

入力
```text
3 5 3
2 1
1 4
2 3
```

出力
```text
Yes
```

(2,1) は左の辺、(1,4) と (2,3) はつながって上の辺に着いていますが、左や下にはつながっていません。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W, K = data[:3]
    w = W + 2
    number = {}
    for i in range(K):
        number[data[3 + 2 * i] * w + data[4 + 2 * i]] = i
    parent = list(range(K + 2))  # K = 上か右、K + 1 = 左か下

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    for i in range(K):
        r, c = data[3 + 2 * i], data[4 + 2 * i]
        near = []
        if r == 1 or c == W:
            near.append(K)
        if c == 1 or r == H:
            near.append(K + 1)
        v = r * w + c
        for u in (v + 1, v + w - 1, v + w, v + w + 1):  # 反対側は、相手から見る
            if u in number:
                near.append(number[u])
        for j in near:
            a, b = find(i), find(j)
            if a != b:
                parent[a] = b
    print("No" if find(K) == find(K + 1) else "Yes")


main()
```

計算量：O(K log K)

## 間違えやすいところ

- ななめにつながった障害物も、壁になります。

## 覚えておきたいこと

とても広いマス目の「通れるか」は、**障害物が8方向で、辺から辺までつながるか**を調べる。
