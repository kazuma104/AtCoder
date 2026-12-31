# ABC450 C - Puddles

[問題ページ](https://atcoder.jp/contests/abc450/tasks/abc450_c) ／ [コード](./C.py) ／ [一覧へ戻る](../README.md)

**使う考え方：外側の白を先に塗り、残りを数える**

## 問題の要約

白黒のマス目で、上下左右につながった白マスのかたまりのうち、マス目の一番外側のマスを含まないものの個数を求めてください。

- H, W ≤ 1000

## 考え方

まず、一番外側の白マスから**深さ優先探索**をして、つながった白マスを全部黒く塗ります。これで、外側に触れるかたまりは、全部なくなります。

残った白マスのかたまりを、塗りながら数えれば、それが答えです。

まわりに黒い枠を付けておくと、はみ出しを調べなくて済みます。

## 小さい例で確認

入力
```text
5 5
#####
#.#.#
###..
#..##
#####
```

出力
```text
2
```

右側のかたまりは、外側に触れるので数えません。

## コード

```python
import sys


def main():
    data = sys.stdin.buffer.read().split()
    H, W = int(data[0]), int(data[1])
    w = W + 1
    # 上下と右に黒い枠を付けて、1 列に並べる
    grid = bytearray(b"#" * w + b"".join([row + b"#" for row in data[2:]]) + b"#" * w)

    def paint(v):
        grid[v] = 35
        stack = [v]
        while stack:
            v = stack.pop()
            for u in (v - 1, v + 1, v - w, v + w):
                if grid[u] == 46:
                    grid[u] = 35
                    stack.append(u)

    for i in range(1, H + 1):
        for j in range(W) if i in (1, H) else (0, W - 1):
            if grid[i * w + j] == 46:
                paint(i * w + j)
    ans = 0
    for v in range(w, (H + 1) * w):
        if grid[v] == 46:
            paint(v)
            ans += 1
    print(ans)


main()
```

計算量：O(H W)

## 間違えやすいところ

- 探索の途中で「外側に触れたら、すぐやめる」とすると、塗り残しができて、二重に数えます。

## 覚えておきたいこと

「外側に触れないかたまり」は、**外側から先に塗りつぶす**と簡単。
