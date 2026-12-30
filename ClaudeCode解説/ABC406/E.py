from math import comb

MOD = 998244353
for _ in range(int(input())):
    N, K = map(int, input().split())
    N += 1  # N 未満を数える
    ans = 0
    high = 0
    r = K  # あと何個 1 を置くか
    for b in range(60, -1, -1):
        if N >> b & 1:
            if r >= 0:
                ans += high * comb(b, r)
                if r >= 1 and b >= 1:
                    ans += ((1 << b) - 1) * comb(b - 1, r - 1)
            high |= 1 << b
            r -= 1
    print(ans % MOD)
