L, A, B, M = map(int, input().split())


def multiply(P, Q):
    return [
        [sum(P[i][k] * Q[k][j] for k in range(3)) % M for j in range(3)]
        for i in range(3)
    ]


def power(P, n):
    result = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    while n > 0:
        if n % 2 == 1:
            result = multiply(result, P)
        P = multiply(P, P)
        n //= 2
    return result


def terms_below(limit):
    # limit 未満の項の個数
    if limit <= A:
        return 0
    return min(L, (limit - 1 - A) // B + 1)


x, s = 0, A
for d in range(1, 19):
    count = terms_below(10**d) - terms_below(10**(d - 1))  # d 桁の項の個数
    if count > 0:
        P = power([[10**d % M, 1, 0], [0, 1, B % M], [0, 0, 1]], count)
        x, s = (
            (P[0][0] * x + P[0][1] * s + P[0][2]) % M,
            (P[1][1] * s + P[1][2]) % M,
        )
print(x)
