def main():
    N = int(input())
    P = [0] + list(map(int, input().split()))
    # メビウス関数
    mu = [0, 1] + [0] * (N - 1)
    for i in range(1, N + 1):
        if mu[i]:
            for j in range(2 * i, N + 1, i):
                mu[j] -= mu[i]
    # μ が 0 でない、2 以上の約数
    divisors = [[] for _ in range(N + 1)]
    for d in range(2, N + 1):
        if mu[d]:
            for j in range(d, N + 1, d):
                divisors[j].append(d)

    count = [0] * (N + 1)
    ans = 0
    for a in range(2, N + 1):
        if mu[a] == 0:
            continue
        total = 0
        for i in range(a, N + 1, a):
            for b in divisors[P[i]]:
                count[b] += 1
                total += mu[b] * count[b]  # 1 + 2 + ... + c を順に足す
        for i in range(a, N + 1, a):
            for b in divisors[P[i]]:
                count[b] = 0
        ans += mu[a] * total
    print(ans)


main()
