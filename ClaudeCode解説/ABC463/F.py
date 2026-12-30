MOD = 998244353
N = int(input())
A = []
for _ in range(N):
    A += list(map(int, input().split()))
S = 2 * N + 5
inverse = [0, 1] + [0] * S
for i in range(2, S + 2):
    inverse[i] = -(MOD // i) * inverse[MOD % i] % MOD
half = inverse[2]


def average(k, n):  # 1 / (k + (n 回のコインの表の回数)) の平均
    total = 0
    c = pow(half, n, MOD)  # C(n, i) / 2^n
    for i in range(n + 1):
        total += c * inverse[k + i] % MOD
        c = c * (n - i) % MOD * inverse[i + 1] % MOD
    return total % MOD


M = max(A)
a = b = c = d = e = 0
for i in range(0, 2 * N, 2):
    x, y = max(A[i], A[i + 1]), min(A[i], A[i + 1])
    if x == y == M:
        a += 1
    elif x == M:
        b += 1
        e += y == M - 1
    elif x == y == M - 1:
        c += 1
    elif x == M - 1:
        d += 1
# 場合 1
win_a = half * average(a, b) % MOD if a else 0  # M 同士
win_b = half * average(a + 1, b - 1) % MOD if b else 0  # M とそれ以外
# 場合 2
tie_all = tie_d = 0
if a == 0:
    p = pow(half, b, MOD)
    tie_all = p * average(b + e + c, d) % MOD
    if d:
        tie_d = p * half % MOD * average(b + e + c + 1, d - 1) % MOD
ans = []
for i in range(2 * N):
    x, y = A[i], A[i ^ 1]
    if x == M:
        ans.append(win_a if y == M else (win_b + tie_all) % MOD)
    elif x == M - 1:
        if y == M:
            ans.append(tie_all)
        elif y == M - 1:
            ans.append(tie_all * half % MOD)
        else:
            ans.append(tie_d)
    else:
        ans.append(0)
print(*ans)
