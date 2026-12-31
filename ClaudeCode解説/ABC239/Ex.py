def main():
    N, M = map(int, input().split())
    MOD = 10**9 + 7
    root = int(M**0.5)
    small = [0] * (root + 2)  # small[m] = E(m)
    large = [0] * (root + 2)  # large[i] = E(M ÷ i)
    inverse = pow(N - 1, MOD - 2, MOD)

    def solve(m):
        total = N
        x = 2
        last = min(N, m)
        while x <= last:
            q = m // x
            end = min(m // q, last)  # 同じ商になる最後の x
            e = small[q] if q <= root else large[M // q]
            total += e * (end - x + 1) % MOD
            x = end + 1
        return total % MOD * inverse % MOD

    for m in range(1, root + 1):
        small[m] = solve(m)
    for i in range(root + 1, 0, -1):
        if M // i > root:
            large[i] = solve(M // i)
    print(large[1] if M > root else small[M])


main()
