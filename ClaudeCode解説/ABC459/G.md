# ABC459 G - Golf 2

[問題ページ](https://atcoder.jp/contests/abc459/tasks/abc459_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：座標を45度回すと、差の大きい2つの数にできる**

## 問題の要約

(0, 0) から (X, Y) へ、コマを動かします。1回の動きは、「縦横の一方に A、もう一方に B」（向きは自由）です。最小の回数を求めてください（できなければ −1。テストケースは T 個）。

- T ≤ 2×10^5、A < B ≤ 10^6、X, Y ≤ 10^6

## 考え方

### 式にする

「横 A・縦 B」の動きを n_1 回、「横 B・縦 A」を n_2 回行うとします。

```
X = A p + B q、 Y = A s + B r
```

p と r は、n_1 個の ±1 の合計なので、`|p|, |r| ≤ n_1` で、偶奇は n_1 と同じです。q と s も、n_2 について同じです。だから、回数は、

```
max(|p|, |r|) + max(|q|, |s|)   （p と r、q と s の偶奇が同じとき）
```

`A p + B q = X` の整数の解は、1つを見つければ、`p = p_0 + b k、q = q_0 − a k`（a, b は最大公約数で割ったもの）と全部書けます。Y の方も l で書けます。(k, l) を動かして、最小を探します。

### 調べる範囲

回数の式は (k, l) について下にふくらんだ形なので、小数での最小は、「|p| = |r| かつ |q| = |s|」「p = r = 0」「q = s = 0」のどれかの点にあります。その近くの整数だけを調べたいです。

しかし、A と B が近いと、谷がとてもゆるやかになり、遠くの点が最小になることがあります。

### 45度回す

`U = X + Y、V = X − Y` で考えると、同じ動きは、「一方に `B − A`、もう一方に `A + B`」になります。同じ形の問題です。`B ÷ A` が 1 に近いときは、`(A + B) ÷ (B − A)` が大きくなります。**比が 1 + √2 以上になる方**を選べば、谷が急になり、近くだけを調べれば十分です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3
1 2 1 1
1 3 1 0
2 4 6 2
```

出力
```text
2
-1
2
```

1つ目は、桂馬の動きで斜め 1 マスです。(2, −1) と (−1, 2) です。3つ目は (4, 2)、(2, …) を使います。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    out = []
    for i in range(1, 1 + 4 * data[0], 4):
        A, B, X, Y = data[i], data[i + 1], data[i + 2], data[i + 3]
        if B * B < 2 * A * B + A * A:  # B / A が 1 + √2 より小さい
            A, B, X, Y = B - A, A + B, X + Y, X - Y
        g, y = A, B
        while y:
            g, y = y, g % y
        if X % g or Y % g:
            out.append(-1)
            continue
        a, b, x, y = A // g, B // g, X // g, Y // g
        inverse = pow(a, -1, b) if b > 1 else 0
        p0 = x * inverse % b
        q0 = (x - a * p0) // b
        s0 = y * inverse % b
        r0 = (y - a * s0) // b
        # p = p0 + b k, q = q0 - a k, s = s0 + b l, r = r0 - a l
        # 小数での最小の点の候補
        low = 1e30
        n = a * a + b * b
        m = b * b - a * a
        points = [(-p0 / b, r0 / a), (q0 / a, -s0 / b)]
        for e in (1, -1):  # p = e r
            for f in (1, -1):  # q = f s
                # b k + e a l = e r0 - p0,  -a k - f b l = f s0 - q0
                c, d = e * r0 - p0, f * s0 - q0
                det = -f * b * b + e * a * a
                points.append(((-f * b * c - e * a * d) / det, (b * d + a * c) / det))
        for k, l in points:
            t = max(abs(p0 + b * k), abs(r0 - a * l)) + max(abs(q0 - a * k), abs(s0 + b * l))
            if t < low:
                low, bk, bl = t, k, l
        k0, l0 = round(bk), round(bl)
        best = 1 << 60
        for k in range(k0 - 3, k0 + 4):
            p, q = p0 + b * k, q0 - a * k
            for l in range(l0 - 3, l0 + 4):
                r, s = r0 - a * l, s0 + b * l
                if (p ^ r) & 1 == 0 and (q ^ s) & 1 == 0:
                    t = max(abs(p), abs(r)) + max(abs(q), abs(s))
                    if t < best:
                        best = t
        out.append(best if best < 1 << 60 else -1)
    print("\n".join(map(str, out)))


main()
```

計算量：O(T × (log B + 49))

## 間違えやすいところ

- 偶奇の条件があるので、割り切れても、行けないことがあります。

## 覚えておきたいこと

縦と横が入れかわる動きは、**X + Y と X − Y** で見ると、別の似た問題になる。解きやすい方を選ぶ。
