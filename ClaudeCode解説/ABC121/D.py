A, B = map(int, input().split())


def g(n):
    # 0 から n までの XOR
    return [n, 1, n + 1, 0][n % 4]


print(g(B) ^ g(A - 1))
