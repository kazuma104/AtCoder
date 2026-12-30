# ABC301 F - Anti-DDoS

[問題ページ](https://atcoder.jp/contests/abc301/tasks/abc301_f) ／ [コード](./F.py) ／ [一覧へ戻る](../README.md)

**使う考え方：初めて同じ大文字が出るまでを、まとめて数える**

## 問題の要約

大文字と小文字の4文字で、1・2・4文字目が大文字、3文字目が小文字、1文字目と2文字目が同じものを「DDoS 型」とします。文字列 S の「?」を大文字か小文字に変えて、DDoS 型を部分列に含まないようにする方法は何通りですか（998244353 で割った余り）。

- |S| ≤ 3×10^5

## 考え方

前から読んでいくと、DDoS 型には次の順番で近づきます。

- **A**：同じ大文字がまだ2回出ていない
- **B**：同じ大文字が2回出たが、その後に小文字が出ていない
- **C**：その後に小文字が出たが、その後に大文字が出ていない
- その後に大文字が出たら、だめ

それぞれの状態の方法の数を、1文字ずつ計算します。

### A の数

i 文字目まで読んだとき、はっきり書かれた大文字が f 種類（全部違う）、「?」が q 個あるとします。j 個の「?」を大文字にするなら、

```
C(q, j) × （残りの 26 − f 種類から、違うものを順に j 個） × 26^(q − j)
```

通りです。大文字は26種類なので、j は 0〜26 だけです。書かれた大文字に同じものが出てきたら、A は 0 になります。

### B と C

- A → B：`（A の前の数 × その文字の選び方） − A の今の数`
- B → B：大文字が来る、B → C：小文字が来る、C → C：小文字が来る

最後に A + B + C が答えです。

## 小さい例で確認

入力
```text
DD??S
```

出力
```text
676
```

3・4文字目が両方大文字（26×26 通り）ならよく、小文字が1つでもあると、後の S で完成します。

## コード

```python
import numpy as np

MOD = 998244353
S = input()
n = len(S)
fact = [1] * (n + 1)
p26 = [1] * (n + 1)
for i in range(1, n + 1):
    fact[i] = fact[i - 1] * i % MOD
    p26[i] = p26[i - 1] * 26 % MOD
inv = [1] * (n + 1)
inv[n] = pow(fact[n], MOD - 2, MOD)
for i in range(n, 0, -1):
    inv[i - 1] = inv[i] * i % MOD
fact, inv, p26 = (np.array(x, dtype=np.int64) for x in (fact, inv, p26))

# i 文字目までの ? の個数 q と、書かれた大文字の種類 f
q, f = [0], [0]
seen = set()
for c in S:
    if c == "?":
        q.append(q[-1] + 1)
        f.append(f[-1])
    else:
        if c.isupper():
            if c in seen:
                break  # ここから先は A = 0
            seen.add(c)
        q.append(q[-1])
        f.append(len(seen))
q, f = np.array(q), np.array(f)
total = np.zeros(len(q), dtype=np.int64)
for j in range(27):
    order = [0] * 27  # 26 - f 種類から順に j 個選ぶ方法
    for k in range(27):
        x = 1
        for t in range(j):
            x = x * max(26 - k - t, 0) % MOD
        order[k] = x
    ok = q >= j
    a, b = q[ok], f[ok]
    ways = fact[a] * inv[a - j] % MOD * int(inv[j] if j <= n else 0) % MOD
    ways = ways * p26[a - j] % MOD * np.array(order)[b] % MOD
    total[ok] = (total[ok] + ways) % MOD
A = total.tolist() + [0] * (n + 1 - len(q))

B = C = 0
for i, c in enumerate(S):
    upper = 26 if c == "?" else int(c.isupper())
    lower = 26 if c == "?" else int(c.islower())
    start = A[i] * (upper + lower) - A[i + 1]
    B, C = (B * upper + start) % MOD, (C + B) * lower % MOD
print((A[n] + B + C) % MOD)
```

計算量：O(26 |S|)

## 間違えやすいところ

- 1・2文字目と4文字目は、違う大文字でもよいです。

## 覚えておきたいこと

「この順番で出てこない」条件は、**どこまで出てきたか**の状態に分けて数える。
