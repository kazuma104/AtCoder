# ABC243 Ex - Builder Takahashi (Enhanced version)

[問題ページ](https://atcoder.jp/contests/abc243/tasks/abc243_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ぐるっと囲む一番短い輪を数える**

## 問題の要約

H×W のマスで、S から G へ行けないように `.` のマスに壁を建てます（`O` には建てられない）。できるか判定し、最小の枚数と、その建て方の数を求めてください（998244353 で割った余り）。

- H, W ≤ 100

## 考え方

### 壁は輪になる

S と G を分ける壁は、**8方向でつながった輪**です。ただし、マス目の**外側**も壁と同じように使えるので、端のマス同士は、外側を通してつながっていると考えます。

### 輪が S と G を分ける条件

S から G への道 P を1本決めます（まっすぐ進んで1回曲がる道）。輪が S と G を分けるのは、輪が P を**奇数回横切る**ときです。

P の片側（図で右上側）を U とし、「P のマスと U のマスの間の移動」を「横切った」と数えます。

### 一番短い輪

輪は必ず P のマスを通ります。P のマス c ごとに、

1. 状態（マス、横切った回数の偶奇）で幅優先探索をし、`(c, 偶数)` から `(c, 奇数)` への**最短の長さと、その数**を求める
2. c を使えなくして、次のマスへ進む（同じ輪を2回数えないため）

右回りと左回りで2回数えるので、最後に 2 で割ります。

### 端のマス同士の移動

端のマスは最大400個あり、全部の組を辺にすると多すぎます。「偶奇ごとに、端のマスに初めて着いた距離 d」のとき、まだ着いていない端のマスは全部 d+1 になるので、1回だけまとめて処理します。端のマス同士が隣り合っているときは、二重に数えないように、外側を通る方だけを使います。

計算が多いので、**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 3
S..
...
..G
```

出力
```text
Yes
2 2
```

S の隣の2マス、または G の隣の2マスをふさぎます。

## コード

```python
def main():
    H, W = map(int, input().split())
    MOD = 998244353
    C = [input() for _ in range(H)]

    def find(ch):
        for i in range(H):
            for j in range(W):
                if C[i][j] == ch:
                    return i, j

    # 向きをそろえる：S は左上側、G は右下側。
    # まっすぐな道が端にあるときは、左端か下端に来るようにする
    if find("S")[0] > find("G")[0]:
        C = C[::-1]
    if find("S")[1] > find("G")[1]:
        C = [row[::-1] for row in C]
    sx, sy = find("S")
    gx, gy = find("G")
    if sy == gy == W - 1:
        C = [row[::-1] for row in C]
    if sx == gx == 0:
        C = C[::-1]
    sx, sy = find("S")
    gx, gy = find("G")

    # 道 P：S から下へ進み、右へ曲がって G へ
    path = [(x, sy) for x in range(sx, gx + 1)] + [(gx, y) for y in range(sy + 1, gy + 1)]
    on_path = set(path)

    def upper(x, y):  # P の右上側か
        if sx == gx:
            return x < gx
        if sy == gy:
            return y > sy
        return x < gx and y > sy

    def edge(x, y):
        return x in (0, H - 1) or y in (0, W - 1)

    # 状態の番号は (マスの番号) * 2 + 偶奇
    V = 2 * H * W
    graph = [[] for _ in range(V)]
    border = [False] * V
    outside = [[], []]
    for x in range(H):
        for y in range(W):
            if C[x][y] != ".":
                continue
            v = (x * W + y) * 2
            if edge(x, y):
                border[v] = border[v + 1] = True
                outside[0].append(v)
                outside[1].append(v + 1)
            for a in range(max(0, x - 1), min(H, x + 2)):
                for b in range(max(0, y - 1), min(W, y + 2)):
                    if (a, b) == (x, y) or C[a][b] != ".":
                        continue
                    p, q = (x, y) in on_path, (a, b) in on_path
                    flip = int((p and not q and upper(a, b)) or (q and not p and upper(x, y)))
                    if not flip and edge(x, y) and edge(a, b):
                        continue  # 外側を通る方で数える
                    to = (a * W + b) * 2
                    graph[v].append(to + flip)
                    graph[v + 1].append(to + 1 - flip)

    best = 10**9
    ways = 0
    removed = [False] * V
    for x, y in path[1:-1]:
        if C[x][y] != ".":
            continue
        start = (x * W + y) * 2
        goal = start + 1
        dist = [-1] * V
        count = [0] * V
        dist[start] = 0
        count[start] = 1
        now = [start]
        d = 0
        used = [False, False]  # 外側をもう通ったか
        while now and d < best and dist[goal] < 0:
            d += 1
            following = []
            for v in now:
                c = count[v]
                for to in graph[v]:
                    if dist[to] < 0 and not removed[to]:
                        dist[to] = d
                        following.append(to)
                    if dist[to] == d:
                        count[to] = (count[to] + c) % MOD
            for k in (0, 1):
                if used[k]:
                    continue
                total = 0
                for v in now:
                    if border[v] and v & 1 == k:
                        total += count[v]
                        used[k] = True
                if used[k]:
                    for to in outside[k]:
                        if dist[to] < 0 and not removed[to]:
                            dist[to] = d
                            following.append(to)
                        if dist[to] == d:
                            count[to] = (count[to] + total) % MOD
            now = following
        if dist[goal] > 0:
            if dist[goal] < best:
                best = dist[goal]
                ways = 0
            if dist[goal] == best:
                ways += count[goal]
        removed[start] = removed[goal] = True

    if best == 10**9:
        print("No")
    else:
        print("Yes")
        print(best, ways * pow(2, MOD - 2, MOD) % MOD)


main()
```

計算量：O((H + W) × HW)

## 間違えやすいところ

- 端のマスを通って外側に出る輪を忘れると、壁が多く必要だと思ってしまいます。

## 覚えておきたいこと

平面で2点を分ける壁は、**道を奇数回横切る輪**。偶奇を状態に入れて最短路を求める。
