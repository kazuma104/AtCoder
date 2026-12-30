# ABC266 Ex - Snuke Panic (2D)

[問題ページ](https://atcoder.jp/contests/abc266/tasks/abc266_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：3つの条件の順番に並ぶ最大の鎖**

## 問題の要約

平面の上で、N 匹が時刻 T_i に場所 (X_i, Y_i) に出てきます。時刻 0 に原点から始めて、x 方向は両向き、y 方向は**プラスの向きだけ**に、1秒に1進めます。捕まえた大きさの合計の最大値を求めてください。

- N ≤ 10^5

## 考え方

### 移動できる条件

i から j へ間に合うのは、`Y_i ≤ Y_j` かつ `T_j − T_i ≥ |X_j − X_i| + (Y_j − Y_i)` のときです。絶対値を2つの式に分けると、

- `Y_i ≤ Y_j`
- `T_i − X_i − Y_i ≤ T_j − X_j − Y_j`（U とする）
- `T_i + X_i − Y_i ≤ T_j + X_j − Y_j`（V とする）

の3つの条件になります。最初の場所（0, 0, 0）から行けるのは、U ≥ 0 かつ V ≥ 0 のものです。

### 分割統治

3つの数が全部小さい順になる列の、大きさの合計の最大を求めます。(Y, U, V) の順に並べておくと、後ろのものから前のものへは行けません。そこで、範囲を半分に分けて、

1. 前半の答えを全部求める
2. 前半から後半への移動を、まとめて計算する。Y の条件は成り立っているので、U の小さい順に見て、V の順番の **BIT（最大値）**を使う
3. 後半の答えを求める

とします（**CDQ 分割統治**）。

計算が多いので、**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3
1 1 0 5
3 0 2 4
4 0 1 7
```

出力
```text
12
```

1匹目から3匹目へは、3秒で |−1| + 1 = 2 なので間に合います。5 + 7 = 12 です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    points = []
    for i in range(1, len(data), 4):
        t, x, y, a = data[i:i + 4]
        u, v = t - x - y, t + x - y
        if u >= 0 and v >= 0:  # 最初の場所から行ける
            points.append((y, u, v, a))
    points.sort()
    n = len(points)
    if n == 0:
        print(0)
        return
    U = [p[1] for p in points]
    values = {v: i + 1 for i, v in enumerate(sorted({p[2] for p in points}))}
    V = [values[p[2]] for p in points]
    A = [p[3] for p in points]
    size = len(values)
    best = [0] * n  # ここの前までの最大
    bit = [0] * (size + 1)

    def solve(l, r, order):  # order = l 〜 r-1 を U の小さい順に並べたもの
        if r - l == 1:
            return
        m = (l + r) // 2
        left = [i for i in order if i < m]
        right = [i for i in order if i >= m]
        solve(l, m, left)
        k = 0
        for j in right:
            while k < len(left) and U[left[k]] <= U[j]:
                i = left[k]
                x = best[i] + A[i]
                p = V[i]
                while p <= size and bit[p] < x:
                    bit[p] = x
                    p += p & -p
                k += 1
            p = V[j]
            x = best[j]
            while p > 0:
                if bit[p] > x:
                    x = bit[p]
                p &= p - 1
            best[j] = x
        for i in left[:k]:  # BIT を元にもどす
            p = V[i]
            while p <= size and bit[p]:
                bit[p] = 0
                p += p & -p
        solve(m, r, right)

    solve(0, n, sorted(range(n), key=lambda i: U[i]))
    print(max(b + a for b, a in zip(best, A)))


main()
```

計算量：O(N log² N)

## 間違えやすいところ

- 前半を全部終えてから、後半への移動を計算し、その後に後半の中を計算します。順番が大切です。

## 覚えておきたいこと

3つの条件の DP は、「**並べ替えで1つ、分割統治で1つ、BIT で1つ**」と減らす。
