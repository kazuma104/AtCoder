# ABC254 G - Elevators

[問題ページ](https://atcoder.jp/contests/abc254/tasks/abc254_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：上へ行けるだけ行くジャンプ**

## 問題の要約

N 棟のビルがあり、同じ階は1分で移動できます。M 基のエレベーターは、ビル A_i の B_i〜C_i 階を動きます（1階1分）。ビル X の Y 階からビル Z の W 階までの最短時間を答えてください。

- N, M, Q ≤ 2×10^5

## 考え方

### 準備

同じビルの、つながっている（重なる）エレベーターは、1つにまとめます。向きは逆でも同じなので、Y ≤ W（上へ行く）とします。

### 時間の内訳

むだに上下しなければ、上下の時間は `W − Y` です。だから、**ビルの間の移動の回数**を最小にすればよいです。

- 最初のビルで行ける一番上の階を h とする
- 最後のビルで、W 階から下りて行ける一番下の階を g とする

`h ≥ g` なら、ビルが違えば1回の移動で済みます。同じビルの同じエレベーターなら 0 回です。

`h < g` なら、間のエレベーターに乗りかえます。1回の乗りかえで、「下の端が h 以下のエレベーターの中で、**一番上まで行けるもの**」に乗るのが一番良いです（貪欲法）。g に届いたら、最後のビルに移ります（+1回）。

### ダブリング

乗りかえの先は決まっているので、「1, 2, 4, 8, … 回乗りかえた先」の表を作っておけば、質問ごとに log M 回で必要な回数が分かります。

## 小さい例で確認

入力
```text
2 3 3
1 1 5
2 4 9
1 8 12
1 2 2 7
1 1 1 12
2 1 1 3
```

出力
```text
6
13
3
```

2つ目は 1→2→1 と移るので 11 + 2 = 13 分です。

## コード

```python
import sys
from bisect import bisect_right


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, Q = data[:3]
    pos = 3
    building = [[] for _ in range(N + 1)]
    for _ in range(M):
        a, b, c = data[pos:pos + 3]
        pos += 3
        building[a].append((b, c))
    lows = [[] for _ in range(N + 1)]  # まとめた後の下の端と上の端
    highs = [[] for _ in range(N + 1)]
    elevators = []
    for v in range(1, N + 1):
        building[v].sort()
        for b, c in building[v]:
            if highs[v] and b <= highs[v][-1]:
                highs[v][-1] = max(highs[v][-1], c)
            else:
                lows[v].append(b)
                highs[v].append(c)
        elevators += zip(lows[v], highs[v])

    elevators.sort()
    bottoms = [b for b, c in elevators]
    E = len(elevators)
    # best[i] = 最初の i+1 個の中で、一番上まで行ける階
    best = []
    for b, c in elevators:
        best.append(max(c, best[-1]) if best else c)
    # up[0][i] = 階 best[i] から 1 回乗りかえた後の番号（best の番号で表す）
    up = [[bisect_right(bottoms, h) - 1 for h in best]]
    while (1 << len(up)) <= E:
        last = up[-1]
        up.append([last[i] for i in last])

    out = []
    for _ in range(Q):
        x, y, z, w = data[pos:pos + 4]
        pos += 4
        if y > w:
            x, y, z, w = z, w, x, y
        i = bisect_right(lows[x], y) - 1
        h = max(y, highs[x][i]) if i >= 0 else y  # ここから上に行ける階
        if x == z and h >= w:
            out.append(w - y)
            continue
        i = bisect_right(lows[z], w) - 1
        g = lows[z][i] if i >= 0 and highs[z][i] >= w else w
        if h >= g:
            out.append(w - y + 1)
            continue
        i = bisect_right(bottoms, h) - 1  # 1 回乗りかえる
        if i < 0 or best[i] <= h:
            out.append(-1)
            continue
        times = 1
        if best[i] < g:
            for k in range(len(up) - 1, -1, -1):
                if best[up[k][i]] < g:  # まだ届かない間は進む
                    i = up[k][i]
                    times += 1 << k
            i = up[0][i]
            times += 1
        out.append(w - y + times + 1 if best[i] >= g else -1)
    print("\n".join(map(str, out)))


main()
```

計算量：O((M + Q) log M)

## 間違えやすいところ

- 同じビルでも、エレベーターがつながっていなければ、ほかのビルを通る必要があります。

## 覚えておきたいこと

「行けるだけ遠くへ」の貪欲法を何度も使うときは、**ダブリング**で回数を数える。
