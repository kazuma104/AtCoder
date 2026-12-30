# ABC361 G - Go Territory

[問題ページ](https://atcoder.jp/contests/abc361/tasks/abc361_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：石のない区間を、1つのかたまりとして UnionFind でつなぐ**

## 問題の要約

平面の整数の点に N 個の石があります。上下左右に動いて、石を通らずに (−1, −1) へ行けない点は何個ありますか（石の点は除く）。

- N ≤ 2×10^5、座標は 0〜2×10^5

## 考え方

点は `4 × 10^10` 個あるので、1つずつは調べられません。

### 区間にまとめる

x を1つ決めた縦の列では、石で区切られた、石のない**区間**ができます。区間の中は自由に動けるので、1つのかたまりと見てよいです。

列は −1 〜 200001 で、区間の個数は、全部で「石の個数 + 列の個数」以下です。

### 隣の列とつなぐ

隣り合う列の2つの区間は、y の範囲が重なっていれば行き来できます。両方を下から順に見る方法（しゃくとり）で、重なる組を全部見つけ、**UnionFind** でつなぎます。

最後に、(−1, −1) の区間とつながっていない区間の長さを合計します。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5
1 0
0 1
2 3
1 2
2 1
```

出力
```text
1
```

(1, 1) だけが囲まれています。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    TOP = 200001
    stones = [[] for _ in range(TOP + 2)]  # stones[-1] は x = -1 の列
    for x, y in zip(data[1::2], data[2::2]):
        stones[x].append(y)
    low, high = [], []  # 区間の両はし
    parent = []

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    before = range(0)  # 1 つ前の列の区間の番号
    for x in range(-1, TOP + 1):
        first = len(low)
        y = -1
        for s in sorted(stones[x]) + [TOP + 1]:
            if y <= s - 1:
                parent.append(len(low))
                low.append(y)
                high.append(s - 1)
            y = s + 1
        now = range(first, len(low))
        i, j = before.start, first
        while i < before.stop and j < now.stop:
            if low[i] <= high[j] and low[j] <= high[i]:
                a, b = find(i), find(j)
                if a != b:
                    parent[b] = a
            if high[i] < high[j]:
                i += 1
            else:
                j += 1
        before = now
    outside = find(0)
    print(sum(high[i] - low[i] + 1 for i in range(len(low)) if find(i) != outside))


main()
```

計算量：O(N log N + 座標の大きさ)

## 間違えやすいところ

- 石のまわりを外から回れるように、−1 と 200001 の列（行）も用意します。

## 覚えておきたいこと

広いマス目は、**何もない区間を1つの頂点**にまとめて、隣の列とつなぐ。
