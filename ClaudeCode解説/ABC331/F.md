# ABC331 F - Palindrome Query

[問題ページ](https://atcoder.jp/contests/abc331/tasks/abc331_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：前向きと後ろ向きのハッシュをくらべる**

## 問題の要約

文字列 S に対して、「x 文字目を c に変える」「L〜R 文字目が回文（逆から読んでも同じ）か答える」を Q 回行ってください。

- N ≤ 10^6、Q ≤ 10^5

## 考え方

### ハッシュ

文字列を1つの大きな数に直して（**ハッシュ**）、同じかどうかを数でくらべます。文字 `s_i` と、ランダムに選んだ数 b を使って、

- 前向き：`F = Σ s_i × b^i`
- 後ろ向き：`G = Σ s_i × b^{N−1−i}`

とします。範囲 [l, r] だけの F と G を取り出し、場所のずれを b のべき乗で合わせると、回文なら同じ値になります。

```
F × b^{N−1−r}  と  G × b^l
```

違う文字列が、たまたま同じ値になる確率はとても低いですが、念のため、2つの素数で別々に計算します。

### 変更

1文字変わると、F と G の1つの項だけが変わります。**BIT**（区間の合計がすぐに求まるデータ構造）を使えば、変更も範囲の合計も O(log N) です。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
7 4
abcbacb
2 1 5
2 4 7
1 5 c
2 4 7
```

出力
```text
Yes
No
Yes
```

変更後は abcbccb で、4〜7文字目は bccb です。

## コード

```python
import sys
import random


def main():
    data = sys.stdin.buffer.read().split()
    N, Q = int(data[0]), int(data[1])
    S = [c - 96 for c in data[2]]
    tables = []
    for mod in (2147483647, 1000000007):
        base = random.randrange(1000, mod - 1000)
        power = [1] * (N + 1)
        for i in range(N):
            power[i + 1] = power[i] * base % mod
        F = [0] * (N + 1)
        G = [0] * (N + 1)
        for i in range(1, N + 1):
            F[i] = (F[i] + S[i - 1] * power[i - 1]) % mod
            G[i] = (G[i] + S[i - 1] * power[N - i]) % mod
            j = i + (i & -i)
            if j <= N:
                F[j] += F[i]
                G[j] += G[i]
        tables.append((mod, power, F, G))
    out = []
    pos = 3
    for _ in range(Q):
        l = int(data[pos + 1])
        if data[pos] == b"1":
            c = data[pos + 2][0] - 96
            change = c - S[l - 1]
            S[l - 1] = c
            for mod, power, F, G in tables:
                f = change * power[l - 1] % mod
                g = change * power[N - l] % mod
                i = l
                while i <= N:
                    F[i] = (F[i] + f) % mod
                    G[i] = (G[i] + g) % mod
                    i += i & -i
        else:
            r = int(data[pos + 2])
            ok = True
            for mod, power, F, G in tables:
                f = g = 0
                i = r
                while i:
                    f += F[i]
                    g += G[i]
                    i &= i - 1
                i = l - 1
                while i:
                    f -= F[i]
                    g -= G[i]
                    i &= i - 1
                if f % mod * power[N - r] % mod != g % mod * power[l - 1] % mod:
                    ok = False
                    break
            out.append("Yes" if ok else "No")
        pos += 3
    print("\n".join(out))


main()
```

計算量：O(N + Q log N)

## 間違えやすいところ

- b を決まった数にすると、わざと間違えさせる入力を作られることがあります。ランダムに選びます。

## 覚えておきたいこと

変わる文字列の一致判定は、**ハッシュ + BIT**。
