# ABC345 D - Tiling

[問題ページ](https://atcoder.jp/contests/abc345/tasks/abc345_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：左上から順に、空いたマスを埋める**

## 問題の要約

H×W のマス目を、N 枚の長方形のタイルのうちいくつかを使って（回転してよい）、すき間も重なりもなく埋められるか判定してください。

- N ≤ 7、H, W ≤ 10

## 考え方

空いているマスのうち、**一番上の、一番左のマス**に注目します。このマスは、必ずどれかのタイルの左上の角になります（それより上や左は、もう埋まっているため）。

だから、「どのタイルを、どちらの向きで置くか」だけを決めればよく、置く場所は自然に決まります。試すのは、多くても `7! × 2^7` = 約65万通りです。

マス目を、1つの大きな整数の**ビット**で表すと、「重なっていないか」「埋める」が、整数の計算だけでできます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5 5 5
1 1
3 3
4 4
2 3
2 5
```

出力
```text
Yes
```

4×4 以外の4枚で、ちょうど 25 マスです。

## コード

```python
def main():
    N, H, W = map(int, input().split())
    full = (1 << H * W) - 1
    tiles = []
    for _ in range(N):
        a, b = map(int, input().split())
        shapes = []
        for h, w in {(a, b), (b, a)}:
            if h <= H and w <= W:
                bits = 0
                for i in range(h):
                    bits |= ((1 << w) - 1) << i * W
                shapes.append((w, bits))
        tiles.append(shapes)

    def search(board, used):
        if board == full:
            return True
        empty = full ^ board
        p = (empty & -empty).bit_length() - 1  # 一番小さい番号の空きマス
        room = W - p % W  # 右のはしまでのマスの数
        for k in range(N):
            if not used >> k & 1:
                for w, bits in tiles[k]:
                    t = bits << p
                    if w <= room and t <= full and not board & t:
                        if search(board | t, used | 1 << k):
                            return True
        return False

    print("Yes" if search(0, 0) else "No")


main()
```

計算量：O(N! × 2^N)

## 間違えやすいところ

- 使わないタイルがあってもかまいません。

## 覚えておきたいこと

敷きつめの問題は、**一番左上の空きマス**に、何を置くかを決めていく。
