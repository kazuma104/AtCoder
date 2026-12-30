# ABC372 G - Ax + By < C

[問題ページ](https://atcoder.jp/contests/abc372/tasks/abc372_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：直線の一番低い所をつなげて、格子点を数える**

## 問題の要約

正の整数の組 (x, y) のうち、N 個の条件 `A_i x + B_i y < C_i` を全部満たすものを数えてください（テストケースは T 個、N の合計は 2×10^5 以下）。

## 考え方

### x ごとに数える

x を決めると、y の個数は、

```
min_i floor( (C_i − 1 − A_i x) ÷ B_i )
```

（0 より小さければ 0）です。x は最大 10^9 まであるので、1つずつは調べられません。

### 一番低い直線

`y = (C_i − 1 − A_i x) ÷ B_i` は、右下がりの直線です。何本もの直線の**一番低い所**は、x が大きくなるほど、傾きの急な直線に移っていきます。

傾き `A_i ÷ B_i` の小さい順に並べ、「どの整数 x から、どの直線が一番低いか」を、スタックで求めます（**凸包トリック**）。交わる場所は、整数の割り算だけで正確に計算します。

x の終わりは、全部の条件で y ≥ 1 が作れる `min_i (C_i − 1 − B_i) ÷ A_i` です。

### 切り捨ての合計

1本の直線の、l ≤ x ≤ r の範囲の `floor` の合計は、**floor_sum**（ユークリッドの互除法と同じ考えの方法）で O(log) で求まります。

## 小さい例で確認

入力
```text
2
2
1 1 5
1 2 7
1
5 5 9
```

出力
```text
5
0
```

1つ目は (1,1), (1,2), (2,1), (2,2), (3,1) です。

## コード

```python
import sys


def floor_sum(n, m, a, b):  # Σ_{i=0}^{n-1} (a i + b) // m
    total = 0
    while True:
        total += (a // m) * (n * (n - 1) // 2) + (b // m) * n
        a %= m
        b %= m
        last = a * n + b
        if last < m:
            return total
        n, b = last // m, last % m
        m, a = a, m


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        N = data[p]
        lines = []
        end = 1 << 60
        for i in range(p + 1, p + 1 + 3 * N, 3):
            a, b, c = data[i], data[i + 1], data[i + 2] - 1
            end = min(end, (c - b) // a)
            # 傾き a / b の順に並べるための整数（違う傾きなら、必ず違う値になる）
            lines.append(((a << 62) // b, a, b, c))
        p += 1 + 3 * N
        if end < 1:
            out.append(0)
            continue
        lines.sort()
        hull = []  # (a, b, c, どの x から一番低いか)
        for key, a, b, c in lines:
            start = 1
            while hull:
                a2, b2, c2, s2 = hull[-1]
                d = a * b2 - a2 * b  # 傾きの差（0 以上）
                e = c * b2 - c2 * b
                # (c - a x) / b <= (c2 - a2 x) / b2 となる最小の x
                if d == 0:
                    start = s2 if e < 0 else 1 << 60
                else:
                    start = max(1, -(-e // d))
                if start <= s2:
                    hull.pop()
                    start = 1
                else:
                    break
            if start <= end:
                hull.append((a, b, c, start))
        total = 0
        for k, (a, b, c, l) in enumerate(hull):
            r = hull[k + 1][3] - 1 if k + 1 < len(hull) else end
            if l <= r:
                total += floor_sum(r - l + 1, b, a, c - a * r)
        out.append(total)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N log N + N log C)

## 間違えやすいところ

- 傾きを小数でくらべると、近い傾きを間違えることがあります。

## 覚えておきたいこと

「全部の直線の下側」は、**一番低い直線の列（凸包）**を作り、区間ごとに floor_sum で格子点を数える。
