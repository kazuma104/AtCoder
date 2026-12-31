# ABC456 E - Endless Holidays

[問題ページ](https://atcoder.jp/contests/abc456/tasks/abc456_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行き止まりを取り除いて、残れば無限に続く**

## 問題の要約

N 個の都市と道があり、1 週間は W 日です。都市ごとに、休日の曜日が決まっています。曜日 1 に好きな都市から始め、毎晩、とどまるか隣の都市へ動きます。いつも休日の都市にいられるように、永遠に動き続けられるかを判定してください（N, M の合計は 10^5 以下）。

- W ≤ 10

## 考え方

`(都市, 曜日)` を頂点と考えます。休日の組だけを残し、「次の日に行ける組」へ矢印を付けます。頂点は `N × W` ≤ 100 万個です。

永遠に動き続けられるのは、矢印の**輪（サイクル）**があるときです。輪は、曜日を1周以上するので、必ず曜日 1 を通ります。だから、輪があれば、そこから始められます。

### 輪があるか

**行き止まり**（出ていく矢印がない頂点）を、くり返し取り除きます。頂点を取り除くと、そこへ向かう矢印もなくなり、新しい行き止まりができるかもしれません。最後に頂点が残れば、輪があります。

頂点ごとに、出ていく矢印の本数を持っておき、0 になったら取り除きます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2
2 1
1 2
2
ox
xo
2 1
1 2
3
oox
xox
```

出力
```text
Yes
No
```

1つ目は、都市 1 と 2 を交互に動きます。

## コード

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    p = 1
    out = []
    for _ in range(int(data[0])):
        N, M = int(data[p]), int(data[p + 1])
        p += 2
        near = [[v] for v in range(N)]  # とどまる場合も入れる
        for i in range(p, p + 2 * M, 2):
            u, v = int(data[i]) - 1, int(data[i + 1]) - 1
            near[u].append(v)
            near[v].append(u)
        p += 2 * M
        W = int(data[p])
        S = data[p + 1:p + 1 + N]
        p += 1 + N
        # 頂点の番号は (都市) * W + (曜日)
        degree = [0] * (N * W)
        alive = 0
        stack = []
        for v in range(N):
            row = S[v]
            for w in range(W):
                if row[w] == 111:
                    alive += 1
                    t = w + 1 if w + 1 < W else 0
                    d = 0
                    for u in near[v]:
                        if S[u][t] == 111:
                            d += 1
                    degree[v * W + w] = d
                    if d == 0:
                        stack.append(v * W + w)
        while stack:
            x = stack.pop()
            alive -= 1
            v, w = x // W, x % W
            t = w - 1 if w > 0 else W - 1
            for u in near[v]:
                if S[u][t] == 111:
                    y = u * W + t
                    degree[y] -= 1
                    if degree[y] == 0:
                        stack.append(y)
        out.append("Yes" if alive > 0 else "No")
    print("\n".join(out))


main()
```

計算量：O((N + M) W)

## 間違えやすいところ

- 平日の組は、最初から頂点に入れません。

## 覚えておきたいこと

「永遠に続けられるか」は、**行き止まりを取り除いて、何か残るか**。
