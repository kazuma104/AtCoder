# ABC414 G - AtCoder Express 4

[問題ページ](https://atcoder.jp/contests/abc414/tasks/abc414_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：セグメント木を頂点にした、ダイクストラ法**

## 問題の要約

N 個の駅が座標 x_1 < … < x_N にあります。M 種類の特急は、駅 `[l_i, r_i]` のどこかで乗り、`[L_i, R_i]` のどこかで降り、運賃は `c_i + （乗る駅と降りる駅の距離）` です。駅 1 から各駅までの、運賃の合計の最小を求めてください。

- N, M ≤ 10^5

## 考え方

駅と駅の全部の組に辺を引くと、多すぎます。**セグメント木の区間を頂点**にして、辺の数を減らします。

### 右へ進む特急

「駅 s から乗る」ことを、「s から乗車範囲の右はしまで移動して、そこから特急に乗る」と考えます。途中の距離も運賃に入るので、同じことです。

- **乗る木**：区間の頂点は「その区間の**右はし**に立っている」ことを表す。子から親へ、右はし同士の距離の辺を引く
- 特急 i：`[l_i, r_i]` を分けた区間の頂点から、特急の頂点へ。長さは `c_i + （L_i − 区間の右はし）`
- **降りる木**：区間の頂点は「その区間の**左はし**に立っている」ことを表す。親から子へ、左はし同士の距離の辺を引く
- 特急 i の頂点から、`[L_i, R_i]` を分けた区間の頂点へ。長さは `（区間の左はし − L_i）`

どの辺も 0 以上なので、**ダイクストラ法**が使えます。

### 左へ進む特急

右はしと左はしを入れかえた、別の2本の木を使います。

頂点は約 90万個、辺は1つの特急につき数十本になります。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5 2
0 1 3 10 20
1 3 5 5 5
4 5 2 3 7
```

出力
```text
51 49 -1 25
```

駅 1 から駅 5 へ、5 + 20 = 25 です。そこから駅 3 へは 25 + 7 + 17 = 49 です。

## コード

```python
import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    x = data[2:2 + N]
    size = 1
    while size < N:
        size *= 2
    x_all = x + [x[-1]] * (size - N)
    # 区間の左はしと右はしの座標
    low = [0] * size + x_all
    high = [0] * size + x_all
    for v in range(size - 1, 0, -1):
        low[v] = low[2 * v]
        high[v] = high[2 * v + 1]
    # 頂点の番号
    # A: 乗る木（右へ） 0 〜、B: 乗る木（左へ） S 〜、C: 降りる木（右へ） 2S 〜、
    # D: 降りる木（左へ） 3S 〜、特急 4S 〜
    # 駅そのものは、C の葉で表す（C と D の葉は同じもの、とする）
    S = 2 * size
    board = [[] for _ in range(2 * S)]  # 乗る木の区間 -> 特急
    p = 2 + N
    for i in range(M):
        l, r, L = data[p + 5 * i] - 1 + size, data[p + 5 * i + 1] + size, data[p + 5 * i + 2]
        base = 0 if r - size < L else S
        while l < r:
            if l & 1:
                board[base + l].append(i)
                l += 1
            if r & 1:
                r -= 1
                board[base + r].append(i)
            l >>= 1
            r >>= 1
    INF = 1 << 60
    dist = [INF] * (4 * S + M)
    start = 2 * S + size
    dist[start] = 0
    heap = [(0, start)]

    def push(v, d):
        if d < dist[v]:
            dist[v] = d
            heappush(heap, (d, v))

    while heap:
        d, v = heappop(heap)
        if d > dist[v]:
            continue
        if v < 2 * S:  # 乗る木
            if v < S:
                k = v
                here = high[k]
                if k > 1:
                    push(k >> 1, d + high[k >> 1] - here)
                for i in board[v]:
                    j = p + 5 * i
                    push(4 * S + i, d + data[j + 4] + x[data[j + 2] - 1] - here)
            else:
                k = v - S
                here = low[k]
                if k > 1:
                    push(S + (k >> 1), d + here - low[k >> 1])
                for i in board[v]:
                    j = p + 5 * i
                    push(4 * S + i, d + data[j + 4] + here - x[data[j + 3] - 1])
        elif v < 3 * S:  # 降りる木（右へ）、または駅
            k = v - 2 * S
            if k >= size:  # 駅に着いた：乗る木の葉へ
                push(k, d)
                push(S + k, d)
            else:
                push(2 * S + 2 * k, d)
                push(2 * S + 2 * k + 1, d + low[2 * k + 1] - low[k])
        elif v < 4 * S:  # 降りる木（左へ）
            k = v - 3 * S
            if k >= size:
                push(2 * S + k, d)
            else:
                push(3 * S + 2 * k + 1, d)
                push(3 * S + 2 * k, d + high[k] - high[2 * k])
        else:  # 特急に乗った
            j = p + 5 * (v - 4 * S)
            L, R = data[j + 2] - 1, data[j + 3]
            l, r = L + size, R + size
            if data[j + 1] <= L:  # 右へ：L に立っている
                here = x[L]
                while l < r:
                    if l & 1:
                        push(2 * S + l, d + low[l] - here)
                        l += 1
                    if r & 1:
                        r -= 1
                        push(2 * S + r, d + low[r] - here)
                    l >>= 1
                    r >>= 1
            else:  # 左へ：R に立っている
                here = x[R - 1]
                while l < r:
                    if l & 1:
                        push(3 * S + l, d + here - high[l])
                        l += 1
                    if r & 1:
                        r -= 1
                        push(3 * S + r, d + here - high[r])
                    l >>= 1
                    r >>= 1
    print(*[-1 if d >= INF else d for d in dist[start + 1:start + N]])


main()
```

計算量：O((N + M log N) log N)

## 間違えやすいところ

- 距離も運賃に入るので、区間の「どのはしに立っているか」を決めて、辺の長さを 0 以上にします。

## 覚えておきたいこと

「区間のどこからでも、区間のどこへでも」の辺は、**セグメント木の頂点を使って減らす**。
