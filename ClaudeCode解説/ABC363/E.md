# ABC363 E - Sinking Land

[問題ページ](https://atcoder.jp/contests/abc363/tasks/abc363_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：沈む年ごとに、マスを入れ物に分ける**

## 問題の要約

H×W の島のまわりは海です。1年に1ずつ海面が上がり、海か、沈んだマスに隣り合っていて、標高が海面以下のマスは沈みます。1〜Y 年後の、残っている面積を答えてください。

- H, W ≤ 1000、標高 ≤ 10^5

## 考え方

海に触れているマスは、海面が標高と同じになった年に沈みます。内側のマスは、隣が沈むまで、低くても沈みません。

そこで、**海に触れたマス**を、沈む年ごとの入れ物に入れていきます。

1. 最初に、島のふちのマスを、標高の番号の入れ物に入れる
2. 年 y ごとに、入れ物 y のマスを沈める。まだ海に触れていなかった隣のマスは、`max(y, 標高)` の入れ物に入れる

標高が y 以下の隣のマスは、同じ入れ物 y の後ろに加わり、同じ年に沈みます。

どのマスも1回しか入らないので、O(HW + Y) です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 3 5
10 2 10
3 1 4
10 5 10
```

出力
```text
9
7
6
5
4
```

1 年目は、真ん中の 1 が海に触れていないので沈みません。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W, Y = data[:3]
    w = W + 2  # まわりを 1 マス囲む
    height = [0] * w
    for i in range(H):
        height += [0] + data[3 + i * W:3 + (i + 1) * W] + [0]
    height += [0] * w
    seen = [h == 0 for h in height]  # 海に触れたか
    boxes = [[] for _ in range(10**5 + 1)]
    for i in range(1, H + 1):
        for j in range(1, W + 1):
            if i in (1, H) or j in (1, W):
                v = i * w + j
                seen[v] = True
                boxes[height[v]].append(v)
    rest = H * W
    out = []
    for y in range(1, Y + 1):
        box = boxes[y]
        for v in box:
            for u in (v + 1, v - 1, v + w, v - w):
                if not seen[u]:
                    seen[u] = True
                    if height[u] > y:
                        boxes[height[u]].append(u)
                    else:
                        box.append(u)
        rest -= len(box)
        out.append(rest)
    print("\n".join(map(str, out)))


main()
```

計算量：O(HW + Y)

## 間違えやすいところ

- 毎年、島全体を調べ直すと、間に合いません。

## 覚えておきたいこと

「時間が来たら広がる」ものは、**時刻ごとの入れ物**に入れて、順に処理する。
