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
