N, D = map(int, input().split())
MOD = 998244353
power = [1] * (max(N, D) + 1)
for i in range(1, len(power)):
    power[i] = power[i - 1] * 2 % MOD

ans = 0
for d in range(N):
    h = N - 1 - d  # 下にある段の数
    ways = 0
    if D <= h:
        ways += 2 * power[D]
    # 1 <= a <= h、1 <= D - a <= h となる a の個数
    count = min(h, D - 1) - max(1, D - h) + 1
    if count > 0:
        ways += count * power[D - 1]
    ans += power[d] * ways
print(ans % MOD)
