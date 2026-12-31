# ABC351 E - Jump Distance Sum

[問題ページ](https://atcoder.jp/contests/abc351/tasks/abc351_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：45度回して、縦と横を別々に足す**

## 問題の要約

斜めに1マスずつ跳ぶウサギがいます。点 A から点 B までの最小の回数を dist(A, B)（行けなければ 0）とします。N 個の点の、全部の組の dist の合計を求めてください。

- N ≤ 2×10^5

## 考え方

### 45度回す

`u = x + y`、`v = x − y` とします。1回跳ぶと、u か v の**どちらか片方だけ**が 2 変わります。

だから、行けるのは u の偶奇が同じ（このとき v の偶奇も同じ）ときで、

```
dist = ( |u の差| + |v の差| ) ÷ 2
```

です。

### 差の合計

u の偶奇で2つのグループに分け、グループの中の全部の組について、u の差と v の差を別々に合計します。

小さい順に並べると、i 番目（0 から）の値 a は、「i 回足され、（後ろの個数）回引かれる」ので、差の合計は `Σ a_i × (2i − n + 1)` です。

## 小さい例で確認

入力
```text
3
0 0
1 3
5 6
```

出力
```text
3
```

(0,0) → (1,3) が3回で、(5,6) へはどちらからも行けません。

## コード

```python
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
X, Y = data[1::2], data[2::2]
groups = [[[], []], [[], []]]
for x, y in zip(X, Y):
    g = groups[(x + y) % 2]
    g[0].append(x + y)
    g[1].append(x - y)
total = 0
for g in groups:
    for values in g:
        values.sort()
        n = len(values)
        total += sum(a * (2 * i - n + 1) for i, a in enumerate(values))
print(total // 2)
```

計算量：O(N log N)

## 間違えやすいところ

- 偶奇が違う点同士は 0 なので、同じグループに混ぜてはいけません。

## 覚えておきたいこと

斜めの移動は、**x + y と x − y** に変えると、縦と横に分けられる。
