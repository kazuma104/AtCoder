# ABC455 F - Merge Slimes 2

[問題ページ](https://atcoder.jp/contests/abc455/tasks/abc455_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：コストは順番によらない。合計と、2乗の合計**

## 問題の要約

数列 A（最初は全部 0）に、「l〜r 番目に a を足し、その区間の数をスライムの重さと考えて、1つになるまで合成する」を Q 回行います。重さ x と y の合成のコストは x × y です。毎回、コストの合計の最小を、998244353 で割った余りで答えてください（合成しても A は変わらない）。

- N, Q ≤ 10^5

## 考え方

### コスト

最初のスライム i と j は、いつか必ず1回だけ「別々の相手」として合成されます。そのとき、コストの中に `B_i × B_j` が1回入ります。だから、合計は**どの順番でも同じ**で、

```
Σ_{i<j} B_i B_j = ( （合計）² − （2乗の合計） ) ÷ 2
```

### 区間に足す

**遅延セグメント木**で、区間ごとに「合計 s」と「2乗の合計 q」を持ちます。長さ n の区間の全部に a を足すと、

```
q → q + 2 a s + a² n
s → s + a n
```

足す区間と、答える区間が同じなので、足した区間の s と q を、その場で合計すれば、1回の操作で両方できます。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
3 2
1 3 2
2 3 1
```

出力
```text
12
9
```

2 回目は 3 × 3 です。

## コード

```python
import sys


def main():
    MOD = 998244353
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    height = N.bit_length()
    size = 1 << height
    s = [0] * (2 * size)
    q = [0] * (2 * size)
    plus = [0] * (2 * size)
    half = (MOD + 1) // 2
    out = []
    for i in range(2, 2 + 3 * Q, 3):
        l, r, a = data[i] - 1 + size, data[i + 1] + size, data[i + 2]
        # 両はしの上にある区間の情報を、下へ伝える
        for h in range(height, 0, -1):
            n = 1 << (h - 1)
            for v in (l >> h, (r - 1) >> h):
                x = plus[v]
                if x:
                    for u in (2 * v, 2 * v + 1):
                        q[u] = (q[u] + 2 * x * s[u] + x * x % 998244353 * n) % 998244353
                        s[u] = (s[u] + x * n) % 998244353
                        plus[u] = (plus[u] + x) % 998244353
                    plus[v] = 0
        total = square = 0
        x, y = l, r
        n = 1
        a %= MOD
        while x < y:
            for v in ((x,) if x & 1 else ()) + ((y - 1,) if y & 1 else ()):
                q[v] = (q[v] + 2 * a * s[v] + a * a % 998244353 * n) % 998244353
                s[v] = (s[v] + a * n) % 998244353
                plus[v] = (plus[v] + a) % 998244353
                total += s[v]
                square += q[v]
            x = (x + 1) >> 1
            y >>= 1
            n *= 2
        for h in range(1, height + 1):
            for v in (l >> h, (r - 1) >> h):
                if plus[v] == 0:
                    s[v] = (s[2 * v] + s[2 * v + 1]) % 998244353
                    q[v] = (q[2 * v] + q[2 * v + 1]) % 998244353
        total %= MOD
        out.append((total * total - square) % MOD * half % MOD)
    print("\n".join(map(str, out)))


main()
```

計算量：O(N + Q log N)

## 間違えやすいところ

- 最小のコストを探す必要はありません。どの順番でも同じです。

## 覚えておきたいこと

「x × y のコスト」の合成は、**全部の2つ組の積の合計**。合計と2乗の合計で書ける。
