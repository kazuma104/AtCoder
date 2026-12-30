# ABC449 F - Grid Clipping

[問題ページ](https://atcoder.jp/contests/abc449/tasks/abc449_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：黒いマスの間のすき間を、セグメント木で足す**

## 問題の要約

H×W のマス目に、黒いマスが N 個あります。縦 h・横 w の長方形で、黒いマスを含まないものは、いくつありますか。

- H, W ≤ 10^9、N ≤ 2×10^5

## 考え方

長方形の一番上の行 r を決めます。関係があるのは、行が `r 〜 r + h − 1` の黒いマスだけです。r を 1 ずつ動かすと、黒いマス (R, C) は、r = `R − h + 1` で入り、r = `R + 1` で出ます。

### 1つの r の答え

関係のある黒いマスの列を、小さい順に並べ、両はしに 0 と W + 1 の壁を置きます。隣り合う2つの列 a < b の間に、横 w の長方形を置く方法は、`max(0, b − a − w)` 通りです。その合計が答えです。

### セグメント木

列の値を並べて、**セグメント木**を作ります。区間ごとに、

- 一番左の、ある列
- 一番右の、ある列
- その間に置ける方法の合計

を持てば、2つの区間を合わせるのは、「左の合計 + 右の合計 + （左の一番右と、右の一番左の間）」です。

黒いマスの出入りのたびに更新し、次に変わるまでの行の数を掛けて足します。同じ列に黒いマスがいくつもあることがあるので、個数を数えておきます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
4 5 2 2
2
2 3
4 1
```

出力
```text
7
```

12 か所のうち、(2,3) を含むのは 4 か所、(4,1) を含むのは 1 か所で、12 − 5 = 7 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W, h, w, N = data[:5]
    R, C = data[5::2], data[6::2]
    xs = sorted(set(C) | {0, W + 1})
    index = {x: i for i, x in enumerate(xs)}
    size = 1 << len(xs).bit_length()
    left = [-1] * (2 * size)
    right = [-1] * (2 * size)
    free = [0] * (2 * size)

    def change(i, x):  # 列 xs[i] を入れる（x = -1 なら消す）
        i += size
        left[i] = right[i] = x
        i >>= 1
        while i:
            a, b = 2 * i, 2 * i + 1
            if left[a] < 0:
                left[i], right[i], free[i] = left[b], right[b], free[b]
            elif left[b] < 0:
                left[i], right[i], free[i] = left[a], right[a], free[a]
            else:
                left[i], right[i] = left[a], right[b]
                gap = left[b] - right[a] - w
                free[i] = free[a] + free[b] + (gap if gap > 0 else 0)
            i >>= 1

    change(0, 0)
    change(len(xs) - 1, W + 1)
    last = H - h + 1  # 一番上の行 r の最大
    events = []
    for r, c in zip(R, C):
        events.append((max(1, r - h + 1), index[c], 1))
        if r + 1 <= last:
            events.append((r + 1, index[c], -1))
    events.sort()
    count = [0] * len(xs)
    ans = 0
    now = 1
    for r, i, d in events:
        if r > last:
            break
        if r > now:
            ans += (r - now) * free[1]
            now = r
        count[i] += d
        if d == 1 and count[i] == 1:
            change(i, xs[i])
        elif d == -1 and count[i] == 0:
            change(i, -1)
    ans += (last + 1 - now) * free[1]
    print(ans)


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 長方形の一番上の行は、`H − h + 1` までしか動けません。

## 覚えておきたいこと

「何も含まない長方形」は、**一番上の行を動かし、残った列のすき間**を足す。すき間の合計は、セグメント木で持てる。
