# ABC271 Ex - General General

[問題ページ](https://atcoder.jp/contests/abc271/tasks/abc271_h) ／ [コード](./Ex.py) ／ [一覧へ戻る](../README.md)

**使う考え方：主に使う2方向と、余りの1手**

## 問題の要約

(0,0) にある駒を (A,B) に動かします。8方向のうち、使える方向だけが決まっています。最小の回数を求めてください（無理なら −1）。T 個の場合に答えてください。

- T ≤ 10^4、|A|, |B| ≤ 10^9

## 考え方

### 使う方向は多くない

A と B は大きいですが、最小の回数では、たくさん使う方向は**2つ**だけで十分です（3つ以上をたくさん使っているなら、ほかの組み合わせに直しても回数が増えないようにできる）。

2つの方向 u, v を決めると、`(A, B) = p u + q v` となる p, q は、連立方程式で1つに決まります。0以上の整数なら使えます。

### 余りの1手

例えば、u = (1,1), v = (1,−1) では、A + B が奇数のマスには行けません。しかし、もう1つの方向を**1回だけ**使えば行けることがあります。2つの方向の行列式は 1 か 2 なので、余りは1手で直せます。

だから、

- 主に使う2方向（または1方向だけ）
- 最初に1回だけ使う方向（使わないことも含む）

を全部試して、一番少ない回数を選びます。1つの場合につき、多くても `28 × 9` 通りくらいです。

小さい盤では、幅優先探索の答えと一致することを確認しています。

## 小さい例で確認

入力
```text
2
5 3 10100000
5 3 01000101
```

出力
```text
8
5
```

2つ目は、(1,1) を4回と (1,−1) を1回です。

## コード

```python
import sys


def main():
    data = sys.stdin.read().split()
    D = [(1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1)]
    INF = 10**18
    out = []
    for t in range(int(data[0])):
        A, B, s = data[1 + 3 * t:4 + 3 * t]
        A, B = int(A), int(B)
        use = [D[i] for i in range(8) if s[i] == "1"]
        best = INF if (A, B) != (0, 0) else 0
        for ex, ey, first in [(0, 0, 0)] + [(x, y, 1) for x, y in use]:
            a, b = A - ex, B - ey  # 余りの 1 手を使った後の目標
            if a == 0 and b == 0:
                best = min(best, first)
                continue
            for i in range(len(use)):
                ux, uy = use[i]
                if a * uy == b * ux and a * ux + b * uy > 0:  # 1 方向だけ
                    best = min(best, first + max(abs(a), abs(b)))
                for j in range(i):
                    vx, vy = use[j]
                    det = ux * vy - uy * vx
                    if det == 0:
                        continue
                    p = a * vy - b * vx
                    q = ux * b - uy * a
                    if p % det == 0 and q % det == 0:
                        p //= det
                        q //= det
                        if p >= 0 and q >= 0 and first + p + q < best:
                            best = first + p + q
        out.append(best if best < INF else -1)
    print("\n".join(map(str, out)))


main()
```

計算量：O(T × 方向の選び方)

## 間違えやすいところ

- 目標が (0,0) なら、0回です。

## 覚えておきたいこと

たくさん使う種類は**次元の数（2つ）だけ**。余りは少ない手数で直して、全部試す。
