# ABC429 G - Sum of Pow of Mod of Linear

[問題ページ](https://atcoder.jp/contests/abc429/tasks/abc429_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：回る動きを、小さい範囲にまとめていく**

## 問題の要約

`Σ_{k=0}^{N−1} X^{(Ak + B) mod M}` を R で割った余りを求めてください（R は素数とは限らない。テストケースは T 個）。

- T ≤ 100、N, M, R ≤ 10^9

## 考え方

### むずかしい所

`X^{−M}` が使えれば、床関数の和と同じ方法で解けます。でも、R が素数でないと、割り算ができないことがあります。だから、**割り算をしない**方法が必要です。

### 回る動き

`y = (Ak + B) mod M` は、0〜M−1 の上を動きます。`a = A`、`b = M − A` とすると、

- `y < b` なら、a 上がる（**上り**）
- `y ≥ b` なら、b 下がる（**下り**）

です。合計するのは、通った場所の `X^y` です。

### 小さい範囲だけを見る

a < b のとき、0 以上 b 未満の場所だけを見ることにします。b 以上へ上った後は、必ずすぐに下りてくるので、「上って下りる」を、まとめて1つの「`b − a` 下がる」動きと考えます。まとめた動きの重みは、出発点の `X^y` に対する倍率で、

```
上りの重み + X^a × 下りの重み
```

です。途中の場所は、いつも出発点より上なので、X の**マイナス乗は出てきません**。a ≥ b のときも同じようにできます。

こうすると、(a, b) は (a, b − a) か (a − b, b) に小さくなります。まとめて何回分も行えば（等比数列の和を使う）、**ユークリッドの互除法**と同じ回数で、a か b が 0 になります。0 になったら、同じ場所に止まり続ける動きなので、すぐに計算できます。

### 始まりと終わり

- 始まりの場所が、小さい範囲の外にあるときは、中に入るまで、今の動きで進む
- 残りの回数が、まとめた動きの長さより少なくなったら、まとめる前の動きにもどって、残りを進む

等比数列の和 `1 + r + … + r^{k−1}` は、割り算を使わず、「半分の長さの和から2倍にする」方法で求めます。

## 小さい例で確認

入力
```text
2
4 5 2 1 3 100
3 4 0 3 2 7
```

出力
```text
40
3
```

1つ目の指数は 1, 3, 0, 2 なので、3 + 27 + 1 + 9 = 40 です。

## コード

```python
import sys


def solve(N, M, A, B, X, R):
    def geometric(r, k):  # 1 + r + ... + r^(k-1)
        total, power = 0, 1  # 長さ n の和と、r^n
        for bit in bin(k)[2:]:
            total = total * (1 + power) % R
            power = power * power % R
            if bit == "1":
                total = (total * r + 1) % R
                power = power * r % R
        return total

    y, n, ans = B, N, 0

    def run(level):  # 同じ種類の動きを、できるだけ続ける。1 回もできなければ False
        nonlocal y, n, ans
        a, b, up, down, long_up, long_down = level
        if y < b:
            if n < long_up:
                return False
            k = n // long_up
            if a > 0:
                k = min(k, (b - y + a - 1) // a)
            ans += pow(X, y, R) * up % R * geometric(pow(X, a, R), k)
            y += k * a
            n -= k * long_up
        else:
            if n < long_down:
                return False
            k = n // long_down
            if b > 0:
                k = min(k, (y - b) // b + 1)
            y -= k * b
            ans += pow(X, y + b, R) * down % R * geometric(pow(X, b, R), k)
            n -= k * long_down
        return True

    # (上がる量, 下がる量, 上りの重み, 下りの重み, 上りの長さ, 下りの長さ)
    a, b, up, down, long_up, long_down = A, M - A, 1 % R, 1 % R, 1, 1
    levels = []
    while True:
        level = (a, b, up, down, long_up, long_down)
        levels.append(level)
        if a == 0 or b == 0:
            break
        if a < b:
            k = b // a
            down = (up * geometric(pow(X, a, R), k) + pow(X, a * k, R) * down) % R
            long_down += k * long_up
            b -= k * a
        else:
            k = a // b
            up = (up + down * pow(X, a - (k - 1) * b, R) * geometric(pow(X, b, R), k)) % R
            long_up += k * long_down
            a -= k * b
        ok = True
        while ok and y >= a + b:  # 小さい範囲に入るまで進む
            ok = run(level)
        if not ok:
            break
    for level in reversed(levels):
        while n > 0 and run(level):
            pass
    return ans % R


data = list(map(int, sys.stdin.buffer.read().split()))
for i in range(1, len(data), 6):
    print(solve(*data[i:i + 6]))
```

計算量：1つのテストケースにつき O(log² M)

## 間違えやすいところ

- R が素数でないときは、逆元を使えません。R = 1 のときの答えは 0 です。

## 覚えておきたいこと

`(Ak + B) mod M` は**円の上を回る動き**。小さい範囲だけを見て、動きをまとめていくと、互除法になる。
