# ABC476 G - Increasing Popcount

[問題ページ](https://atcoder.jp/contests/abc476/tasks/abc476_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ブロックごとに popcount を1つ選び、だんだん小さくする**

## 問題の要約

L〜R の整数 i に、正の整数 A_i を割り当てます。「i < j で A_i = A_j なら、i の 2 進数での 1 の個数（popcount）は、j の popcount より真に小さい」という条件を満たすとき、A の最大値の最小を求めてください（テストケースは T 個）。

- T ≤ 10^4、R ≤ 10^18

## 考え方

### 言いかえ

同じ値の集まりは、「i が増えると popcount も真に増える列」です。L〜R を、できるだけ少ない列に分けます。

どの2つも同じ列に入れない集まりは、「i が増えると **popcount が増えない**（同じか減る）列」です。列の最小の個数は、このような列の**最長の長さ**と同じです（ディルワースの定理）。

### 2 の累乗のブロック

`[x, x + 2^k)`（x は 2^k の倍数）というブロックでは、popcount は `（x の popcount） + （下の k 桁の popcount）` です。popcount が v の数は `C(k, v − popcount(x))` 個です。

ブロックの中では、途中で popcount を下げるより、**1つの値だけを選ぶ**方が得です。二項係数は真ん中が一番大きい山の形なので、下げて得をするなら、最初からその値を選ぶ方がよいからです。

### DP

L〜R を、左から順に、大きいブロック（120 個以下）に分けます。`best[v]` = 最後に選んだ popcount が v のときの最長、とすると、ブロックごとに

```
new[v] = max_{u ≥ v} best[u] + C(k, v − popcount(x))
```

v を大きい方から見れば、最大を持ちながら O(60) で計算できます。**PyPy** で提出してください。

## 小さい例で確認

入力
```text
2
1 3
4 9
```

出力
```text
2
3
```

1つ目の popcount は 1, 1, 2 です。2つ目は 1, 2, 2, 3, 1, 2 で、(2, 2, 1) や (2, 2, 2) です。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.read().split()))
    C = [[0] * 130 for _ in range(61)]
    for n in range(61):
        C[n][0] = 1
        for r in range(1, n + 1):
            C[n][r] = C[n - 1][r - 1] + C[n - 1][r]
    out = []
    for i in range(1, len(data), 2):
        x, end = data[i], data[i + 1] + 1
        best = [0] * 61
        while x < end:
            k = (x & -x).bit_length() - 1  # x から始められる一番大きいブロック
            while x + (1 << k) > end:
                k -= 1
            c = bin(x).count("1")
            row = C[k]
            m = 0
            for v in range(60, c - 1, -1):
                if best[v] > m:
                    m = best[v]
                best[v] = m + row[v - c]
            x += 1 << k
        out.append(max(best))
    print("\n".join(map(str, out)))


main()
```

計算量：O(T × 120 × 60)

## 間違えやすいところ

- popcount が同じものは、同じ値にできません。だから「増えない列」には、同じ popcount も続けて入れられます。

## 覚えておきたいこと

列に分ける最小の個数は、**逆の条件の最長の列**。2 の累乗のブロックでは、popcount の個数は二項係数。
