# ABC409 G - Accumulation of Wealth

[問題ページ](https://atcoder.jp/contests/abc409/tasks/abc409_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：生まれた時刻ごとに、増える割合を掛ける**

## 問題の要約

最初の列は (1) です。N − 1 回、「確率 p で、新しい番号を加える」「確率 1 − p で、今の列から1つを同じ確率で選び、同じ番号を加える」をくり返します。最後の、番号 k の個数の期待値を、k = 1〜N について求めてください（998244353 で割った余り）。

- N ≤ 10^5

## 考え方

`q = 1 − p` とします。

### 生まれた後の増え方

列の長さが n のとき、番号 k が c 個あると、次に k が加わる確率は `q × c/n` です。だから、期待値は1回で `(1 + q/n)` 倍になります。

番号 k が、t 番目の要素として生まれたら、最後の個数の期待値は、

```
G(t) = Π_{n = t}^{N−1} (1 + q/n)
```

です。後ろから順に掛ければ、全部の t について求まります。

### いつ生まれるか

番号 k（k ≥ 2）が t 番目に生まれるのは、2〜t−1 番目の中に、新しい番号がちょうど k − 2 回あって、t 番目も新しい番号のときです。確率は `C(t − 2, k − 2) × p^{k−1} × q^{t−k}` です。

### 全部の k をまとめて

```
ans_k = p^{k−1} / (k−2)! × Σ_t  { (t−2)! G(t) } × { q^{t−k} / (t−k)! }
```

これは「t − k の差で掛け合わせる」形なので、片方を逆に並べると**たたみ込み**になり、**FFT** で一度に計算できます。k = 1 は G(1) です。

## 小さい例で確認

入力
```text
3 50
```

出力
```text
124780546
124780545
748683265
```

期待値は 15/8、7/8、1/4 です。番号 3 が生まれるのは、2 回とも新しい番号のときです。

## コード

```python
import numpy as np

MOD = 998244353


def multiply(a, b):  # 15 ビットずつに分けて、誤差の出ない FFT
    n = len(a) + len(b) - 1
    size = 1 << n.bit_length()
    a1, a0 = np.fft.rfft(a >> 15, size), np.fft.rfft(a & 32767, size)
    b1, b0 = np.fft.rfft(b >> 15, size), np.fft.rfft(b & 32767, size)

    def back(x):
        return np.rint(np.fft.irfft(x, size)[:n]).astype(np.int64) % MOD

    high = back(a1 * b1)
    middle = back(a1 * b0 + a0 * b1)
    low = back(a0 * b0)
    return ((high << 15) % MOD * (1 << 15) + (middle << 15) + low) % MOD


N, P = map(int, input().split())
p = P * pow(100, -1, MOD) % MOD
q = (1 - p) % MOD
fact = [1] * (N + 1)
inv_fact = [1] * (N + 1)
for i in range(1, N + 1):
    fact[i] = fact[i - 1] * i % MOD
inv_fact[N] = pow(fact[N], -1, MOD)
for i in range(N, 0, -1):
    inv_fact[i - 1] = inv_fact[i] * i % MOD
G = [1] * (N + 1)
for n in range(N - 1, 0, -1):
    inverse = inv_fact[n] * fact[n - 1] % MOD  # 1 / n
    G[n] = G[n + 1] * (1 + q * inverse) % MOD
A = np.array([fact[t - 2] * G[t] % MOD for t in range(2, N + 1)], dtype=np.int64)
B = []
power = 1
for j in range(N - 1):
    B.append(power * inv_fact[j] % MOD)
    power = power * q % MOD
B = np.array(B[::-1], dtype=np.int64)
S = multiply(A, B)[N - 2:].tolist()  # S[k - 2] が、k についての合計
ans = [G[1]]
power = p
for k in range(2, N + 1):
    ans.append(S[k - 2] * power % MOD * inv_fact[k - 2] % MOD)
    power = power * p % MOD
print("\n".join(map(str, ans)))
```

計算量：O(N log N)

## 間違えやすいところ

- p = 0 や p = 1 のときも、`0^0 = 1` として正しく計算できます。

## 覚えておきたいこと

期待値は「**生まれる時刻** × **その後の倍率**」に分ける。C(t, k) が付いた和は、階乗に分けてたたみ込み。
