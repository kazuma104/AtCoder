def main():
    MOD = 998244353
    N, M = map(int, input().split())
    A = [0] + list(map(int, input().split()))
    B = [0] + list(map(int, input().split()))
    whole = sum([i * A[i] for i in range(N + 1)])
    suffix = A + [0]
    for i in range(N, -1, -1):
        suffix[i] += suffix[i + 1]
    ans = 0
    for j in range(1, M + 1):
        s = 0
        for t in range(j, N + 1, j):
            s += suffix[t]
        ans = (ans + B[j] * ((whole - j * s) % MOD)) % MOD
    print(ans)


main()
