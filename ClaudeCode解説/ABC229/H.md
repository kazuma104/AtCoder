# ABC229 H - Advance or Eat

[問題ページ](https://atcoder.jp/contests/abc229/tasks/abc229_h) ／ [コード](./H.py) ／ [一覧へ戻る](../README.md)

**使う考え方：局面に点数を付ける**

## 問題の要約

N×N のマスに白と黒の駒があります。先手は「白を1つ上に進める」か「黒を1つ食べる」、後手は「黒を1つ上に進める」か「白を1つ食べる」を行います。動かせなくなった方の負けです。どちらが勝ちますか。

- N ≤ 8

## 考え方

### 列ごとに分かれる

駒は上に進むだけなので、それぞれの**列は独立したゲーム**です。1手で、どれか1つの列だけが変わります。

### 局面の点数

2人のできることが違うゲームでは、Grundy 数は使えません。代わりに、「**先手が何手分の余裕を持っているか**」を表す点数を付けます（**超現実数**という考え方）。

- 点数が正なら先手（高橋君）が有利、負なら後手が有利
- 列ごとの点数を**足せば**、全体の点数になる

ある列で、先手が動かした後の点数の最大を L、後手が動かした後の点数の最小を R とします。このゲームでは、いつも L < R になります（自分が動かすと自分の余裕が減る）。その列の点数は、**L と R の間にある「一番簡単な数」**と決まっています。

- 間に整数があれば、0 に一番近い整数
- なければ、分母が 2, 4, 8, … の分数の中で、分母が一番小さいもの

### 勝ち負け

合計が正なら高橋君の勝ちです。0 のときは「先に動く方が負け」なので、後手のすぬけ君の勝ちです。

列の状態は最大 `3^8` = 6561 通りなので、メモ化再帰で全部計算できます。

## 小さい例で確認

入力
```text
1
W
```

出力
```text
Snuke
```

白を進める先も、食べる黒もないので、高橋君は動けません。

## コード

```python
from fractions import Fraction
from functools import lru_cache
from math import floor, ceil


def simplest(left, right):
    # left < x < right となる、一番簡単な数
    if (left is None or left < 0) and (right is None or right > 0):
        return Fraction(0)
    if right is None or (left is not None and left >= 0):
        x = Fraction(floor(left) + 1)  # 正の側
    else:
        x = Fraction(ceil(right) - 1)  # 負の側
    size = 1
    while not ((left is None or left < x) and (right is None or x < right)):
        size *= 2
        x = Fraction(floor(left * size) + 1, size)
    return x


@lru_cache(None)
def value(column):
    # column は上から順に並べた文字列
    left, right = [], []
    for i, c in enumerate(column):
        if c == ".":
            continue
        eaten = value(column[:i] + "." + column[i + 1:])
        moved = None
        if i > 0 and column[i - 1] == ".":
            moved = value(column[:i - 1] + c + "." + column[i + 1:])
        if c == "W":  # 進めるのは先手、食べるのは後手
            right.append(eaten)
            if moved is not None:
                left.append(moved)
        else:
            left.append(eaten)
            if moved is not None:
                right.append(moved)
    return simplest(max(left, default=None), min(right, default=None))


N = int(input())
S = [input() for _ in range(N)]
total = sum(value("".join(column)) for column in zip(*S))
print("Takahashi" if total > 0 else "Snuke")
```

計算量：O(3^N × N)

## 間違えやすいところ

- 点数の合計が 0 のときは、先に動く高橋君の負けです。

## 覚えておきたいこと

2人の動かし方が違うゲームは、**局面に数（超現実数）を付けて足す**。
