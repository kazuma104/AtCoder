N, M = map(int, input().split())
n = N + 1
ans = 0
for i in range(60):
    if M >> i & 1:
        q, r = divmod(n, 2 << i)
        ans += q * (1 << i) + max(0, r - (1 << i))
print(ans % 998244353)
