# ABC367 E - Permute K times

[問題ページ](https://atcoder.jp/contests/abc367/tasks/abc367_e) ／ [コード](./E.py) ／ [一覧へ戻る](../README.md)

**使う考え方：行き先の表を、2倍ずつ合成する**

## 問題の要約

`B_i = A_{X_i}` という数列 B を作り、A を B に取りかえます。これを K 回行った後の A を求めてください。

- N ≤ 2×10^5、K ≤ 10^18

## 考え方

1回行うと A_{X_i}、2回行うと A_{X_{X_i}} になります。つまり、K 回行った後の i 番目は、「i から始めて、`i → X_i` を K 回たどった場所」の A です。

K は大きいので、**ダブリング**を使います。

- 1回分の行き先の表 X から、2回分、4回分、8回分、…の表を作る（`X[X]`）
- K を2進数で見て、1 のビットの分だけたどる

K は 60 ビットなので、60 回で終わります。numpy なら、表の合成が `X[X]` と書けます。

## 小さい例で確認

入力
```text
7 3
5 2 6 3 1 4 6
1 2 3 5 7 9 3
```

出力
```text
7 2 3 5 1 9 3
```

i = 1 は 1 → 5 → 1 → 5 とたどるので、A_5 = 7 です。

## コード

```python
import numpy as np

N, K = map(int, input().split())
X = np.array(input().split(), dtype=np.int64) - 1
A = np.array(input().split(), dtype=np.int64)
place = np.arange(N)
while K:
    if K & 1:
        place = X[place]
    X = X[X]
    K >>= 1
print(*A[place].tolist())
```

計算量：O(N log K)

## 間違えやすいところ

- K = 0 のときは、元の A のままです。

## 覚えておきたいこと

「同じ移動を K 回」は、**2倍ずつの表**（ダブリング）で O(log K)。
