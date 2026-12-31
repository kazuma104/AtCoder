def main():
    N = int(input())
    A = list(map(int, input().split()))
    MOD = 998244353
    rank = {a: i for i, a in enumerate(sorted(set(A)), 1)}
    SIZE = len(rank)
    tree = [0] * (SIZE + 1)
    HALF = (MOD + 1) // 2

    ans = 0
    power = HALF  # 2^(j-1)
    inverse = 1  # (1/2)^j
    for a in A:
        a = rank[a]
        total = 0
        x = a
        while x > 0:
            total += tree[x]
            x -= x & -x
        ans = (ans + total % MOD * power) % MOD
        x = a
        while x <= SIZE:
            tree[x] += inverse
            x += x & -x
        power = power * 2 % MOD
        inverse = inverse * HALF % MOD
    print(ans)


main()
