def main():
    N, M = map(int, input().split())
    A = list(map(int, input().split()))
    t = sum(A) // M
    total = [0]
    for a in A:
        total += [s + a for s in total]
    dp = [0] * (1 << N)
    for mask in range(1, 1 << N):
        best = 0
        rest = mask
        while rest:
            low = rest & -rest
            if dp[mask ^ low] > best:
                best = dp[mask ^ low]
            rest ^= low
        if total[mask] % t == 0:
            best += 1
        dp[mask] = best
    print(M - dp[-1])


main()
