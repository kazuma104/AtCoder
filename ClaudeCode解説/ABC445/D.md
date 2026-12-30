# ABC445 D - Reconstruct Chocolate

[問題ページ](https://atcoder.jp/contests/abc445/tasks/abc445_d) ／ [コード](./D.py) ／ [一覧へ戻る](../README.md)

**使う考え方：縦か横がぴったり同じピースから、逆に置く**

## 問題の要約

H×W の板チョコを、「手に持ったピースを2つに割り、片方を机に置く」ことをくり返して、N 個のピースにしました。ピースの大きさだけが分かっています。もとの H×W の形に並べる方法を1つ求めてください（回転はできない）。

- N ≤ 2×10^5

## 考え方

最初に割ったとき、机に置いたピースは、「縦が H のまま」か「横が W のまま」のどちらかです。

だから、残りのピースの中から、**縦が今の H と同じもの**、または**横が今の W と同じもの**を探して、

- 縦が同じ：一番左に置き、残りの幅を W − w にする
- 横が同じ：一番上に置き、残りの高さを H − h にする

とくり返せばよいです。

ピースの縦は H 以下なので、縦が H のものがあるかは、**縦が一番大きいピース**を見れば分かります。縦の大きい順と横の大きい順の2つの列を作っておき、使ったピースは飛ばします。

## 小さい例で確認

入力
```text
4 5 3
4 2
1 3
3 3
```

出力
```text
1 1
4 3
1 3
```

縦 4 のピースを左に置き、残りの 4×3 の上に 3×3、下に 1×3 を置きます。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W, N = data[0], data[1], data[2]
    h, w = data[3::2], data[4::2]
    tall = sorted(range(N), key=h.__getitem__)  # 最後が一番大きい
    wide = sorted(range(N), key=w.__getitem__)
    used = [False] * N
    ans = [""] * N
    x, y = 1, 1  # 残りの部分の、左上の場所
    for _ in range(N):
        while used[tall[-1]]:
            tall.pop()
        i = tall[-1]
        if h[i] == H:
            ans[i] = f"{x} {y}"
            y += w[i]
            W -= w[i]
        else:
            while used[wide[-1]]:
                wide.pop()
            i = wide[-1]
            ans[i] = f"{x} {y}"
            x += h[i]
            H -= h[i]
        used[i] = True
    print("\n".join(ans))


main()
```

計算量：O(N log N)

## 間違えやすいところ

- 縦と横の「今の大きさ」は、置くたびに変わります。

## 覚えておきたいこと

手順の結果から元にもどす問題は、**最初の1手が何だったか**を見分ける。
