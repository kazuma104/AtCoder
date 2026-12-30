from math import isqrt


def solve(P, A, B, S, G):
    if S == G:
        return 0
    if A == 0:
        return 1 if G == B else -1
    if A == 1:
        return (G - S) * pow(B, P - 2, P) % P if B else -1
    c = B * pow(1 - A, P - 2, P) % P  # 動かない点
    if S == c or G == c:
        return -1
    t = (G - c) * pow(S - c, P - 2, P) % P
    # A^i = t となる最小の i
    m = isqrt(P) + 1
    table = {}
    x = t
    for j in range(m):
        table[x] = j  # 同じ値なら、大きい j で上書き
        x = x * A % P
    big = pow(A, m, P)
    x = 1
    for k in range(1, m + 1):
        x = x * big % P
        if x in table:
            return m * k - table[x]
    return -1


for _ in range(int(input())):
    print(solve(*map(int, input().split())))
