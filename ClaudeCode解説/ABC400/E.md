# ABC400 E - Ringo's Favorite Numbers 3

[問題ページ](https://atcoder.jp/contests/abc400/tasks/abc400_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：平方根を取ると、素因数が2種類の数**

## 問題の要約

「素因数がちょうど2種類で、どの素因数でも割り切れる回数が偶数」の数を 400 number といいます。A 以下で最大の 400 number を、Q 回答えてください。

- Q ≤ 2×10^5、A ≤ 10^12

## 考え方

割り切れる回数が全部偶数なので、400 number は `m²` の形です。m は、素因数がちょうど2種類の数です。A ≤ 10^12 なので、m ≤ 10^6 です。

1. m の素因数の種類の数を、**ふるい**のように求める。素数 p ごとに、p の倍数に 1 を足していく
2. 「m 以下で、素因数が2種類の最大の数」の表 `best[m]` を作る
3. 質問 A には、`best[√A]` の2乗を答える

## 小さい例で確認

入力
```text
3
404
36
60
```

出力
```text
400
36
36
```

20 = 2² × 5 なので 400、6 = 2 × 3 なので 36 です。

## コード

```python
import sys
from math import isqrt


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    L = 10**6
    kinds = [0] * (L + 1)
    for p in range(2, L + 1):
        if kinds[p] == 0:  # p は素数
            for m in range(p, L + 1, p):
                kinds[m] += 1
    best = [0] * (L + 1)
    for m in range(1, L + 1):
        best[m] = m if kinds[m] == 2 else best[m - 1]
    print("\n".join([str(best[isqrt(a)] ** 2) for a in data[1:]]))


main()
```

計算量：O(L log log L + Q)（L = 10^6）

## 間違えやすいところ

- 平方根は `isqrt` で正確に求めます。

## 覚えておきたいこと

「指数が全部偶数」は**平方数**。平方根を取ると、範囲が小さくなる。
