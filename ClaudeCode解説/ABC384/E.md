# ABC384 E - Takahashi is Slime 2

[問題ページ](https://atcoder.jp/contests/abc384/tasks/abc384_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：隣の一番弱いスライムから吸収する**

## 問題の要約

H×W のマスにスライムがいます。高橋さん（マス (P, Q)）は、隣のスライムの強さが、自分の強さの 1/X **より小さい**とき、吸収して強さを足せます。最後の強さの最大を求めてください。

- H, W ≤ 500

## 考え方

吸収して損をすることはありません。だから、吸収できるものがある間、吸収し続ければよいです。

調べるのは、隣のスライムの中で**一番弱い**ものだけで十分です。それが吸収できなければ、他のものも吸収できません。

隣のスライムを**優先度付きキュー**に入れ、弱い順に取り出します。吸収したら、その隣のスライムをキューに入れます。

割り算の誤差を出さないように、`強さ × X < 自分の強さ` でくらべます。

## 小さい例で確認

入力
```text
3 3 2
2 2
14 6 9
4 9 20
17 15 7
```

出力
```text
28
```

4 を吸収して 13、6 を吸収して 19、9 を吸収して 28 です。

## コード

```python
import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W, X, P, Q = data[:5]
    w = W + 2
    S = [0] * w
    for i in range(H):
        S += [0] + data[5 + i * W:5 + (i + 1) * W] + [0]
    S += [0] * w
    seen = [s == 0 for s in S]  # まわりは、行けないマス
    v = P * w + Q
    power = 0
    seen[v] = True
    heap = [(0, v)]
    mine = S[v]
    S[v] = 0
    power = mine
    while heap:
        s, v = heappop(heap)
        if s * X >= power:
            break
        power += s
        for u in (v - 1, v + 1, v - w, v + w):
            if not seen[u]:
                seen[u] = True
                heappush(heap, (S[u], u))
    print(power)


main()
```

計算量：O(HW log HW)

## 間違えやすいところ

- 「1/X 倍**未満**」なので、ちょうど等しいときは吸収できません。

## 覚えておきたいこと

広がりながら一番小さいものを取るときは、**幅優先探索のキューを、優先度付きキューに**する。
