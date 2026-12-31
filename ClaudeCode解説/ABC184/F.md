# ABC184 F - Programming Contest

[問題ページ](https://atcoder.jp/contests/abc184/tasks/abc184_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：半分全列挙**

## 問題の要約

N 個の数から好きなだけ選び、合計が T 以下になるようにします。合計の最大値を求めてください。

- N ≤ 40、T ≤ 10^9

## 考え方

全部の選び方は `2^40` 通りで、調べられません。T も大きいので、合計ごとの DP もできません。

そこで、数を**半分ずつ**に分けます。20個ずつなら、選び方はそれぞれ `2^20` = 約100万通りです。

1. 前半で作れる合計を全部作る
2. 後半で作れる合計も全部作り、小さい順に並べる
3. 前半の合計 x ごとに、後半から `T − x` 以下で最大のものを二分探索で見つける

numpy を使えば、まとめて速く計算できます。

## 小さい例で確認

入力
```text
3 10
4 5 8
```

出力
```text
9
```

4 + 5 = 9 が最大です。

## コード

```python
import numpy as np

N, T = map(int, input().split())
A = list(map(int, input().split()))


def all_sums(numbers):
    sums = np.zeros(1, dtype=np.int64)
    for a in numbers:
        sums = np.concatenate([sums, sums + a])
        sums = sums[sums <= T]
    return sums


first = all_sums(A[:N // 2])
second = np.sort(all_sums(A[N // 2:]))
# T - x 以下で一番大きいものの位置
place = np.searchsorted(second, T - first, side="right") - 1
print(int((first + second[place]).max()))
```

計算量：O(2^(N/2) × N)

## 間違えやすいところ

- 1つも選ばない場合（合計 0）も含めておきます。

## 覚えておきたいこと

N が 40 くらいなら、**半分ずつ全部試して**組み合わせる。
