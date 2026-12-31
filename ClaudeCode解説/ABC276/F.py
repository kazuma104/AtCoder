def main():
    N = int(input())
    A = list(map(int, input().split()))
    MOD = 998244353
    SIZE = 2 * 10**5
    count = [0] * (SIZE + 1)
    total = [0] * (SIZE + 1)
    all_sum = 0
    S = 0
    out = []
    for k, a in enumerate(A, 1):
        c = s = 0  # a 以下のカードの枚数と合計
        i = a
        while i > 0:
            c += count[i]
            s += total[i]
            i &= i - 1
        S += a + 2 * (c * a + all_sum - s)
        all_sum += a
        i = a
        while i <= SIZE:
            count[i] += 1
            total[i] += a
            i += i & -i
        out.append(S % MOD * pow(k * k, MOD - 2, MOD) % MOD)
    print("\n".join(map(str, out)))


main()
