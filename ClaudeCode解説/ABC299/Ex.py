MOD = 998244353
P = 10**9


def multiply(X, Y):
    columns = list(zip(*Y))
    return [[sum(a * b for a, b in zip(row, col)) % MOD for col in columns] for row in X]


def power(X, n):
    result = [[int(i == j) for j in range(7)] for i in range(7)]
    while n > 0:
        if n & 1:
            result = multiply(result, X)
        X = multiply(X, X)
        n >>= 1
    return result


R = int(input())
sixth = pow(6, MOD - 2, MOD)
# (E(d), E(d-1), ..., E(d-5), 1) → (E(d+1), E(d), ..., E(d-4), 1)
step = [[0] * 7 for _ in range(7)]
step[0] = [sixth] * 6 + [1]
for i in range(1, 6):
    step[i][i - 1] = 1
step[6][6] = 1

# e_j = M[j-1][1]*e_1 + ... + M[j-1][5]*e_5 + M[j-1][6]
M = power(step, P - 1)
rows = [[(int(i == j) - M[i][j + 1]) % MOD for j in range(5)] + [M[i][6]] for i in range(5)]
for c in range(5):  # 掃き出し法
    p = next(i for i in range(c, 5) if rows[i][c])
    rows[c], rows[p] = rows[p], rows[c]
    inv = pow(rows[c][c], MOD - 2, MOD)
    rows[c] = [x * inv % MOD for x in rows[c]]
    for i in range(5):
        if i != c:
            t = rows[i][c]
            rows[i] = [(x - t * y) % MOD for x, y in zip(rows[i], rows[c])]
start = [0] + [row[5] for row in rows] + [1]
last = power(step, R)[0]
print(sum(a * b for a, b in zip(last, start)) % MOD)
