# ABC440 G - Haunted House

[問題ページ](https://atcoder.jp/contests/abc440/tasks/abc440_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：1歩ずつの道順の DP。はしごで登って、またもどれる**

## 問題の要約

F 階のお化け屋敷の各階は H×W のマス目です。同じ階は上下左右に動け、下の階（k + 1 階）の同じ場所へはいつでも行けます。上へは、はしごのあるマスからだけ、すぐ上へ行けます。はしごを1つだけ好きなマスに置いて、出発点から動くとき、通るマスのコインの合計の最大を、Q 回答えてください。

- F ≤ 10、H, W ≤ 500、Q ≤ 10^5

## 考え方

### 部屋にまとめる

同じ階でつながったマスの集まりを**部屋**とします。部屋に入れば、中のコインは全部取れます。一度下の階へ下りると、もどれない（はしごの場所を除く）ので、「どの部屋を順に通るか」という道の問題です。

### はしごを使わない

`plain[v]` = 部屋 v から始めて取れる最大 = `v のコイン + max（すぐ下の部屋の plain）`。

### はしごを使う

下の部屋 x から、はしごで、上の部屋 d に登るとします。d からは、また下りられます。

- 違う部屋 y へ下りる：`x + d + plain[y]`
- x へもどる：x のコインはもう取ったので、`d + plain[x]`

この大きい方を `up(x → d)` とします。y には「d のすぐ下の部屋で、plain が一番大きいもの」を使いたいですが、x 自身ではいけません。だから、**1番目と2番目**を覚えておきます。

### 上から下りてきて、はしごを使う

部屋 v から x へ下りて、x からはしごで登るとき、

- v 以外の部屋 d へ登る：`v + up(x → d)`
- v 自身にもどる：v のコインを2回数えないように、`v + up(x → v) − v`。「v から x に寄り道して、もどって別の部屋へ下りる」動きです

ここでも、x ごとに up の1番目と2番目（別の部屋）を覚えます。

下の階から順に計算すれば、全部のマスを数回ずつ見るだけで求まります。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2 1 3
1#2
345
2
1 1 1
2 1 2
```

出力
```text
15
14
```

上の左 (1) から下 (12) へ行き、はしごで右上 (2) へ登れます。下から始めると 12 + 2 = 14 です。

## コード

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    F, H, W = int(data[0]), int(data[1]), int(data[2])
    w = W + 1
    # 右と下に壁を付けて、1 列に並べる（左はしの左は、前の行の右の壁）
    room = []  # 階ごとの、マス -> 部屋の番号（壁は -1）
    coin = []  # 階ごとの、部屋のコインの合計
    for f in range(F):
        S = b"#".join(data[3 + f * H:3 + f * H + H]) + b"#" * (w + 1)
        r = [-1] * len(S)
        sums = []
        for v in range(H * w):
            if S[v] == 35 or r[v] >= 0:
                continue
            k = len(sums)
            r[v] = k
            total = 0
            stack = [v]
            while stack:
                x = stack.pop()
                total += S[x] - 48
                for y in (x - 1, x + 1, x - w, x + w):
                    if S[y] != 35 and r[y] < 0:
                        r[y] = k
                        stack.append(y)
            sums.append(total)
        room.append(r)
        coin.append(sums)
    ans = [None] * F
    plain = coin[F - 1][:]
    # late[v] = v からすぐに登ることはしないときの最大
    late = plain[:]
    for f in range(F - 2, -1, -1):
        D, X = room[f], room[f + 1]
        cd, cx = coin[f], coin[f + 1]
        cells = [v for v in range(H * w) if D[v] >= 0 and X[v] >= 0]
        n, m = len(cd), len(cx)
        # d のすぐ下の部屋の plain の、1 番目と 2 番目
        first, who, second = [0] * n, [-1] * n, [0] * n
        for v in cells:
            d, x = D[v], X[v]
            p = plain[x]
            if x == who[d]:
                continue
            if p > first[d]:
                first[d], who[d], second[d] = p, x, first[d]
            elif p > second[d]:
                second[d] = p
        # up(x -> d) の、1 番目と 2 番目
        up1, to, up2 = [0] * m, [-1] * m, [0] * m
        values = []
        for v in cells:
            d, x = D[v], X[v]
            y = second[d] if who[d] == x else first[d]
            u = cd[d] + max(cx[x] + y, plain[x])
            values.append(u)
            if d == to[x]:
                continue
            if u > up1[x]:
                up1[x], to[x], up2[x] = u, d, up1[x]
            elif u > up2[x]:
                up2[x] = u
        ans[f + 1] = [max(a, b) for a, b in zip(late, up1)]
        # 上の階へ
        new = [0] * n
        for i, v in enumerate(cells):
            d, x = D[v], X[v]
            u = up2[x] if to[x] == d else up1[x]
            best = max(late[x], u, values[i] - cd[d])
            if best > new[d]:
                new[d] = best
        late = [a + b for a, b in zip(cd, new)]
        plain = [a + b for a, b in zip(cd, first)]
    ans[0] = late
    out = []
    p = 4 + F * H
    for _ in range(int(data[3 + F * H])):
        g, a, b = int(data[p]) - 1, int(data[p + 1]) - 1, int(data[p + 2]) - 1
        p += 3
        out.append(ans[g][room[g][a * w + b]])
    print("\n".join(map(str, out)))


main()
```

計算量：O(F H W + Q)

## 間違えやすいところ

- 下の階のいろいろな部屋へ、全部行けるわけではありません。一度下りたら、もどれないからです。

## 覚えておきたいこと

「自分以外の最大」が必要なときは、**1番目と2番目を（だれのものか、と一緒に）覚える**。
