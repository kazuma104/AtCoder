# ABC211 F - Rectilinear Polygons

[問題ページ](https://atcoder.jp/contests/abc211/tasks/abc211_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：縦の辺で足し引きする**

## 問題の要約

辺が縦か横だけの多角形が N 個あります。質問ごとに、点 (X+0.5, Y+0.5) を中に含む多角形の数を答えてください。

- 頂点の合計 ≤ 4×10^5、Q ≤ 10^5、座標 ≤ 10^5

## 考え方

### 左から右へ動かす

縦の線を左から右へ動かしながら、「今の x で、それぞれの高さ y が何個の多角形の中にあるか」を持っておきます。

中にあるかどうかが変わるのは、多角形の**縦の辺**を通り過ぎるときだけです。

- 左側の辺（ここから中に入る）→ その高さの範囲に +1
- 右側の辺（ここで外に出る）→ その高さの範囲に −1

### 左側か右側か

多角形を1周すると、左側の辺と右側の辺は、**向きが逆**（上向きと下向き）になります。一番左にある縦の辺は必ず「左側」なので、それと同じ向きなら +1、逆なら −1 です。

### 範囲に足して、1点を答える

高さの範囲への足し算と、1点の値は、**BIT** で計算できます（範囲の始まりに足し、終わりで引き、答えは左からの合計）。

質問も x の順に並べ、x 座標が X 以下の辺を全部処理してから答えます。

## 小さい例で確認

入力
```text
1
4
0 0 0 2 2 2 2 0
2
1 1
2 1
```

出力
```text
1
0
```

2×2 の正方形です。(1.5, 1.5) は中、(2.5, 1.5) は外です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    SIZE = 10**5 + 2
    events = [[] for _ in range(SIZE)]  # x ごとの、高さの変化
    pos = 1
    for _ in range(data[0]):
        m = data[pos]
        points = data[pos + 1:pos + 1 + 2 * m]
        pos += 1 + 2 * m
        # 縦の辺 (x, 始まりの y, 終わりの y)
        edges = [(points[i], points[i + 1], points[i + 3]) for i in range(0, 2 * m, 4)]
        x, a, b = min(edges)  # 一番左の辺
        up = a < b
        for x, a, b in edges:
            sign = 1 if (a < b) == up else -1
            events[x].append((min(a, b), sign))
            events[x].append((max(a, b), -sign))

    Q = data[pos]
    pos += 1
    asks = [[] for _ in range(SIZE)]
    for i in range(Q):
        asks[data[pos + 2 * i]].append((data[pos + 2 * i + 1], i))

    tree = [0] * (SIZE + 1)
    ans = [0] * Q
    for x in range(SIZE):
        for y, v in events[x]:
            y += 1
            while y <= SIZE:
                tree[y] += v
                y += y & -y
        for y, i in asks[x]:
            y += 1
            total = 0
            while y > 0:
                total += tree[y]
                y -= y & -y
            ans[i] = total
    print("\n".join(map(str, ans)))


main()
```

計算量：O((頂点の数 + Q) log(座標))

## 間違えやすいところ

- 頂点は「1番目と2番目が縦の辺」「3番目と4番目が縦の辺」…の順に並んでいます。

## 覚えておきたいこと

平面の「何個に含まれるか」は、**線を動かしながら、入る所で +1、出る所で −1**。
