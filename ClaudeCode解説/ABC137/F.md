# ABC137 F - Polynomial Construction

[問題ページ](https://atcoder.jp/contests/abc137/tasks/abc137_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：フェルマーの小定理**

## 問題の要約

素数 p と 0/1 の列 a_0, ..., a_{p−1} があります。`f(i) を p で割った余り` が a_i になる、p−1 次以下の多項式の係数を求めてください。

- p ≤ 2999

## 考え方

### 1か所だけ 1 になる式

フェルマーの小定理より、p の倍数でない x では `x^(p−1)` を p で割った余りは 1 です。だから、

```
1 − (x − i)^(p−1)
```

は、x = i のときだけ 1、それ以外では 0 になります。

a_i = 1 である全部の i について、この式を足せば答えです。

### 係数の計算

二項定理で展開すると、`(x − i)^(p−1)` の x^k の係数は `C(p−1, k) × (−i)^(p−1−k)` です。

`C(p−1, k)` を1回計算しておき、`(−i)` の累乗を、全部の i について同時に（numpy で）掛けていけば、全部で p² 回ほどの計算で済みます。

## 小さい例で確認

入力
```text
2
1 0
```

出力
```text
1 1
```

f(x) = x + 1 は、f(0) = 1、f(1) = 2 → 0 です。

## コード

```python
import numpy as np

p = int(input())
a = np.array(input().split(), dtype=np.int64)
ones = np.nonzero(a)[0]  # a_i = 1 である i
base = -ones % p

# C(p-1, k) を p で割った余り
comb = [1] * p
for k in range(1, p):
    comb[k] = comb[k - 1] * (p - k) * pow(k, p - 2, p) % p

b = [0] * p
power = np.ones(len(ones), dtype=np.int64)  # (-i)^e
for e in range(p):
    k = p - 1 - e
    b[k] = -comb[k] * int(power.sum()) % p
    power = power * base % p
b[0] = (b[0] + len(ones)) % p  # 「1 − ...」の 1 の分
print(*b)
```

計算量：O(p²)

## 間違えやすいところ

- `0^0` は 1 として扱います。最初の `power` を 1 にしているので、i = 0 でも正しく計算できます。

## 覚えておきたいこと

素数 p で割る世界では、**x^(p−1) が「0 か 0 以外か」を見分ける**道具になる。
