# ABC233 G - Strongest Takahashi

[問題ページ](https://atcoder.jp/contests/abc233/tasks/abc233_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：空の行と列で分ける**

## 問題の要約

N×N のマス目にブロックがあります。体力 D を使うと、D×D の正方形の中のブロックを全部壊せます。全部壊すための最小の体力を求めてください。

- N ≤ 50

## 考え方

### 長方形の範囲で考える

`f(長方形)` = その中のブロックを全部壊す最小の体力、とします。

- 1つの正方形でまとめて壊す → `max(高さ, 幅)`
- 2つの長方形に分けて、別々に壊す

重なったり接したりする2つの正方形は、合わせた1つの正方形にしても体力が増えません。だから、分けるときは、間に**ブロックのない行か列**があるときだけ考えれば十分です。

### 無駄をなくす

範囲の端に空の行や列があれば、先に削って、ブロックにぴったりの大きさにします。こうすると、出てくる長方形の種類が少なくなり、メモ化再帰で間に合います。

長方形の中のブロックの数は、**2次元累積和**ですぐに分かります。

## 小さい例で確認

入力
```text
3
#..
...
..#
```

出力
```text
2
```

1×1 で2回壊します。

## コード

```python
import sys
from functools import lru_cache
sys.setrecursionlimit(10**6)

N = int(input())
S = [input() for _ in range(N)]
total = [[0] * (N + 1) for _ in range(N + 1)]
for i in range(N):
    for j in range(N):
        total[i + 1][j + 1] = (total[i][j + 1] + total[i + 1][j] - total[i][j]
                               + (S[i][j] == "#"))


def count(a, b, c, d):  # a〜b-1 行、c〜d-1 列のブロックの数
    return total[b][d] - total[a][d] - total[b][c] + total[a][c]


@lru_cache(None)
def f(a, b, c, d):
    if count(a, b, c, d) == 0:
        return 0
    # 端の空の行と列を削る
    while count(a, a + 1, c, d) == 0:
        a += 1
    while count(b - 1, b, c, d) == 0:
        b -= 1
    while count(a, b, c, c + 1) == 0:
        c += 1
    while count(a, b, d - 1, d) == 0:
        d -= 1
    return g(a, b, c, d)


@lru_cache(None)
def g(a, b, c, d):  # ぴったりの大きさの長方形
    best = max(b - a, d - c)
    for i in range(a + 1, b - 1):
        if count(i, i + 1, c, d) == 0:  # 空の行で分ける
            best = min(best, f(a, i, c, d) + f(i + 1, b, c, d))
    for j in range(c + 1, d - 1):
        if count(a, b, j, j + 1) == 0:  # 空の列で分ける
            best = min(best, f(a, b, c, j) + f(a, b, j + 1, d))
    return best


print(f(0, N, 0, N))
```

計算量：O(N^5)（実際はずっと少ない）

## 間違えやすいところ

- ブロックの大きさは、縦と横の長い方で決まります（正方形なので）。

## 覚えておきたいこと

長方形を分けていく問題は、**範囲を状態にした区間 DP** の2次元版。
