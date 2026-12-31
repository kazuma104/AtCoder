# ABC334 E - Christmas Color Grid 1

[問題ページ](https://atcoder.jp/contests/abc334/tasks/abc334_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：塗ったマスのまわりに、いくつのかたまりがあるか**

## 問題の要約

赤と緑のマスがあります。赤いマスをランダムに1つ選んで緑に変えたとき、緑のかたまり（上下左右でつながったもの）の個数の期待値を求めてください（mod 998244353）。

- H, W ≤ 1000

## 考え方

先に、緑のマスに「かたまりの番号」を付け、かたまりの個数 c を数えます。

赤いマスを緑に変えると、まわりの4マスにある緑のかたまりが、全部1つにつながります。まわりのかたまりが（**違うものだけ数えて**）k 種類なら、個数は

```
c − k + 1
```

になります（k 個が1つになる。k = 0 なら1つ増える）。

全部の赤いマスについて合計し、赤いマスの個数で割ります。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 3
##.
#.#
#..
```

出力
```text
499122178
```

かたまりは2個です。塗った後は 1, 1, 2, 2 個で、平均 3/2 です。

## コード

```python
import sys


def main():
    input = sys.stdin.readline
    H, W = map(int, input().split())
    w = W + 1  # 右と下を赤いマスで囲んで 1 列にする
    grid = []
    for _ in range(H):
        grid += [c == "#" for c in input().strip()] + [False]
    grid += [False] * w
    label = [0] * len(grid)
    c = 0
    for s in range(len(grid)):
        if grid[s] and not label[s]:
            c += 1
            label[s] = c
            stack = [s]
            while stack:
                v = stack.pop()
                for u in (v + 1, v - 1, v + w, v - w):
                    if grid[u] and not label[u]:
                        label[u] = c
                        stack.append(u)
    red = total = 0
    for i in range(H):
        for j in range(W):
            v = i * w + j
            if not grid[v]:
                near = {label[v + 1], label[v - 1], label[v + w], label[v - w]}
                near.discard(0)
                red += 1
                total += c - len(near) + 1
    MOD = 998244353
    print(total * pow(red, MOD - 2, MOD) % MOD)


main()
```

計算量：O(HW)

## 間違えやすいところ

- まわりの緑のマスの数ではなく、違うかたまりの数を数えます。

## 覚えておきたいこと

1マス塗ったときの変化は、**先に番号を付けておいて、まわりだけ**を見る。
