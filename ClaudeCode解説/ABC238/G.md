# ABC238 G - Cubic?

[問題ページ](https://atcoder.jp/contests/abc238/tasks/abc238_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：状態をハッシュでくらべる**

## 問題の要約

数列 A について、L〜R 番目の積が立方数（何かの3乗）かどうかを答えてください（質問は Q 個）。

- N, Q ≤ 2×10^5、A_i ≤ 10^6

## 考え方

立方数 ⇔ 素因数分解したとき、**どの素数の個数も 3 の倍数**

先頭から i 番目までの積について、「素数ごとの個数を 3 で割った余り」の一覧を**状態 i** とします。すると、

L〜R の積が立方数 ⇔ 状態 L−1 と状態 R が**全く同じ**

### ハッシュ

一覧は長すぎて、そのままくらべられません。そこで、素数ごとに大きな**ランダムな数** r_p を決めておき、

```
ハッシュ = Σ (個数を 3 で割った余り) × r_p
```

という1つの数にまとめます。状態が同じならハッシュも同じで、違えばほぼ確実に違う数になります。

A を1つ加えるときは、変わった素数の分だけハッシュを直します。素因数分解は、「一番小さい素因数の表」を作っておくとすぐにできます。

## 小さい例で確認

入力
```text
4 2
2 4 3 9
1 2
2 3
```

出力
```text
Yes
No
```

2×4 = 8 = 2³ です。4×3 = 12 は立方数ではありません。

## コード

```python
import sys
import random


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = data[2:2 + N]
    MAX = 10**6
    smallest = list(range(MAX + 1))  # 一番小さい素因数
    for p in range(2, 1001):
        if smallest[p] == p:
            for q in range(p * p, MAX + 1, p):
                if smallest[q] == q:
                    smallest[q] = p

    rand = {}  # 素数ごとのランダムな数
    count = {}  # 素数ごとの、個数を 3 で割った余り
    value = 0
    state = [0]
    for a in A:
        while a > 1:
            p = smallest[a]
            a //= p
            if p not in rand:
                rand[p] = random.getrandbits(60)
                count[p] = 0
            if count[p] == 2:
                count[p] = 0
                value -= 2 * rand[p]
            else:
                count[p] += 1
                value += rand[p]
        state.append(value)

    out = []
    for i in range(2 + N, 2 + N + 2 * Q, 2):
        out.append("Yes" if state[data[i] - 1] == state[data[i + 1]] else "No")
    print("\n".join(out))


main()
```

計算量：O(10^6 log log 10^6 + N log A + Q)

## 間違えやすいところ

- 積をそのまま計算すると、とても大きな数になってしまいます。

## 覚えておきたいこと

長い一覧が同じかどうかは、**ランダムな数を使ったハッシュ**でくらべる。
