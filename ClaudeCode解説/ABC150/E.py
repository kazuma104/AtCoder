N = int(input())
C = sorted(map(int, input().split()), reverse=True)  # 大きい順
MOD = 10**9 + 7
total = sum((i + 2) * c for i, c in enumerate(C))
print(total * pow(4, N - 1, MOD) % MOD)
