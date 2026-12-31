N = int(input())
A = list(map(int, input().split()))
MOD = 998244353
dp = 1  # 空の列
last = {}  # 値ごとの、前に加える直前の dp
s = 0
for a in A[:-1]:
    s += a
    before = dp
    dp = (2 * dp - last.get(s, 0)) % MOD
    last[s] = before
print(dp)
