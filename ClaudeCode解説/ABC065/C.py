N, M = map(int, input().split())
MOD = 10**9 + 7


def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result = result * i % MOD
    return result


if abs(N - M) >= 2:
    print(0)
else:
    ans = factorial(N) * factorial(M) % MOD
    if N == M:
        ans = ans * 2 % MOD
    print(ans)
