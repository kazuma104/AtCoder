# ABC393 E - GCD of Subset

[問題ページ](https://atcoder.jp/contests/abc393/tasks/abc393_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：約数ごとに、倍数の個数を数える**

## 問題の要約

数列 A があります。i ごとに、A_i を含む K 個を選んだときの、最大公約数の最大を求めてください。

- N ≤ 1.2×10^6、A_i ≤ 10^6

## 考え方

最大公約数を d にできるのは、d の倍数が A の中に K 個以上あり、A_i も d の倍数のときです。だから、答えは「A_i の約数 d のうち、倍数が K 個以上ある、最大のもの」です。

1. 値ごとの個数を数える
2. d ごとに、`d, 2d, 3d, …` の個数を足して、d の倍数の個数を求める
3. d を**小さい順**に見て、K 個以上あれば、`best[d], best[2d], best[3d], …` に d を書きこむ。後の（大きい）d で上書きされるので、最後に残るのが最大

2 と 3 は、`10^6 (1 + 1/2 + 1/3 + …)` ≒ 1400万回ずつです。

**PyPy** で提出してください。

## 小さい例で確認

入力
```text
5 2
2 4 6 9 12
```

出力
```text
2
4
6
3
6
```

6 と 12 の組で 6 になります。

## コード

```python
import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    K = data[1]
    A = data[2:]
    TOP = max(A) + 1
    count = [0] * TOP
    for a in A:
        count[a] += 1
    best = [1] * TOP
    for d in range(1, TOP):
        multiples = 0
        for m in range(d, TOP, d):
            multiples += count[m]
        if multiples >= K:
            for m in range(d, TOP, d):
                best[m] = d
    print("\n".join([str(best[a]) for a in A]))


main()
```

計算量：O(L log L + N)（L = 10^6）

## 間違えやすいところ

- A_i ごとに約数を全部調べると、間に合いません。

## 覚えておきたいこと

「約数・倍数」は、**d ごとに倍数を全部見る**（合計 L log L 回）。
