# ABC269 F - Numbered Checker

[問題ページ](https://atcoder.jp/contests/abc269/tasks/abc269_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：奇数行と偶数行に分けて等差数列**

## 問題の要約

N×M のマス (i, j) に `(i−1)×M + j` が書かれています。i + j が奇数のマスは 0 にします。長方形の範囲の合計を答えてください（998244353 で割った余り、質問は Q 個）。

- N, M ≤ 10^9、Q ≤ 2×10^5

## 考え方

i + j が偶数のマスは、「奇数行の奇数列」と「偶数行の偶数列」の2種類です。それぞれ別に計算して足します。

選んだ行の集まりを I、列の集まりを J とすると、

```
Σ_{i, j} ((i−1)M + j) = M × (Σ (i−1)) × (列の個数) + (行の個数) × (Σ j)
```

行も列も、2つおきの数（等差数列）なので、「個数」と「合計」は、最初の数と最後の数からすぐに求まります。

```
個数 = (最後 − 最初) ÷ 2 + 1、 合計 = (最初 + 最後) × 個数 ÷ 2
```

## 小さい例で確認

入力
```text
3 4
1
1 2 2 4
```

出力
```text
17
```

(1,3) = 3、(2,2) = 6、(2,4) = 8 で合計 17 です。

## コード

```python
import sys
input = sys.stdin.readline
MOD = 998244353


def series(l, r, odd):  # l 〜 r の中の奇数（偶数）の個数と合計
    if l % 2 != odd:
        l += 1
    if r % 2 != odd:
        r -= 1
    if l > r:
        return 0, 0
    count = (r - l) // 2 + 1
    return count, (l + r) * count // 2


N, M = map(int, input().split())
for _ in range(int(input())):
    a, b, c, d = map(int, input().split())
    ans = 0
    for odd in (0, 1):
        rows, row_sum = series(a, b, odd)
        cols, col_sum = series(c, d, odd)
        ans += M * (row_sum - rows) * cols + rows * col_sum
    print(ans % MOD)
```

計算量：O(Q)

## 間違えやすいところ

- 1行だけ、1列だけの範囲では、奇数（偶数）が1つもないことがあります。

## 覚えておきたいこと

市松模様の合計は、**奇数行 × 奇数列**と**偶数行 × 偶数列**に分ける。
