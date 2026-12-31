# ABC268 F - Best Concatenation

[問題ページ](https://atcoder.jp/contests/abc268/tasks/abc268_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：隣同士の入れかえから並べる順番を決める**

## 問題の要約

1〜9 の数字と X からなる文字列が N 個あります。好きな順につなげて、「X と、それより後ろにある数字」の組ごとに、その数字の分だけ点を得ます。点数の最大値を求めてください。

- N、文字の合計 ≤ 2×10^5

## 考え方

文字列の中だけの点数は、順番を変えても同じです。違う文字列の間の点数だけが変わります。

文字列 i の X の個数を `x_i`、数字の合計を `d_i` とします。i を j の前に置くと `x_i × d_j` 点、逆なら `x_j × d_i` 点です。

隣同士の2つを入れかえても、ほかの点数は変わりません。だから、

```
x_i × d_j > x_j × d_i なら、i を前に置く
```

という順番に並べるのが一番良いです。これは、`x ÷ d` の大きい順（d = 0 は無限大）です。割り算の誤差を避けるため、掛け算のままくらべます。

## 小さい例で確認

入力
```text
3
X1
2X
XX9
```

出力
```text
39
```

X1, 2X, XX9 の順です。中だけで 1 + 18、間で 1×2 + 2×9 です。

## コード

```python
import sys
from functools import cmp_to_key
input = sys.stdin.readline

N = int(input())
items = []
score = 0
for _ in range(N):
    x = d = 0
    for c in input().strip():
        if c == "X":
            x += 1
        else:
            d += int(c)
            score += x * int(c)  # 文字列の中だけの点数
    items.append((x, d))
items.sort(key=cmp_to_key(lambda a, b: b[0] * a[1] - a[0] * b[1]))
count = 0  # 今までの X の個数
for x, d in items:
    score += count * d
    count += x
print(score)
```

計算量：O(N log N + 文字の合計)

## 間違えやすいところ

- X も数字もない文字列はないので、(0, 0) はありません。くらべ方は正しく働きます。

## 覚えておきたいこと

並べる順番の問題は、**隣同士の2つを入れかえたときの差**から、並べ方の決まりを見つける。
