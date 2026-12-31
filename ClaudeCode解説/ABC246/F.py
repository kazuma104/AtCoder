def main():
    N, L = map(int, input().split())
    MOD = 998244353
    keys = [sum(1 << (ord(c) - 97) for c in input()) for _ in range(N)]
    power = [pow(c, L, MOD) for c in range(27)]
    ans = 0
    common = [0] * (1 << N)
    common[0] = (1 << 26) - 1
    sign = [-1] * (1 << N)
    for t in range(1, 1 << N):
        low = t & -t
        common[t] = common[t ^ low] & keys[low.bit_length() - 1]
        sign[t] = -sign[t ^ low]
        ans += sign[t] * power[bin(common[t]).count("1")]
    print(ans % MOD)


main()
