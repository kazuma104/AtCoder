# ABC390 E - Vitamin Balance

[問題ページ](https://atcoder.jp/contests/abc390/tasks/abc390_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：ビタミンごとに DP して、目標の量を二分探索**

## 問題の要約

N 個の食べ物は、ビタミン 1, 2, 3 のどれか1つを A_i 含み、C_i カロリーです。合計 X カロリー以下で食べるとき、「一番少ないビタミンの量」の最大を求めてください。

- N, X ≤ 5000

## 考え方

ビタミンごとに別々に考えられます。

`best[v][c]` = c カロリー以下で取れる、ビタミン v の最大の量

これは普通の**ナップサック問題**です。3つ合わせて 5000 × 5000 = 2500万回なので、numpy を使います。

次に、「どのビタミンも g 以上取れるか」を考えます。ビタミン v を g 以上取るのに必要な最小のカロリーは、`best[v]` が小さい順に並んでいるので、`searchsorted` ですぐに分かります。3つの合計が X 以下なら取れます。

g を**二分探索**します。

## 小さい例で確認

入力
```text
5 25
1 8 5
2 3 5
2 7 10
3 2 5
3 3 10
```

出力
```text
3
```

1つ目、2つ目、5つ目を食べると、8, 3, 3 で 20 カロリーです。

## コード

```python
import numpy as np

N, X = map(int, input().split())
best = np.zeros((4, X + 1), dtype=np.int64)
for _ in range(N):
    v, a, c = map(int, input().split())
    best[v, c:] = np.maximum(best[v, c:], best[v, :X + 1 - c] + a)
low, high = 0, 10**9 + 1  # low は取れる、high は取れない
while high - low > 1:
    g = (low + high) // 2
    need = sum(int(np.searchsorted(best[v], g)) for v in (1, 2, 3))
    if need <= X:
        low = g
    else:
        high = g
print(low)
```

計算量：O(NX)

## 間違えやすいところ

- どうしても g 取れないとき、`searchsorted` は X + 1 を返すので、合計は必ず X をこえます。

## 覚えておきたいこと

「一番小さいものを最大に」は、**目標を二分探索**して、それぞれに必要な量を足す。
