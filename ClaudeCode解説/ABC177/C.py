N = int(input())
A = list(map(int, input().split()))
ans = 0
total = 0
for a in A:
    ans += a * total
    total += a
print(ans % (10**9 + 7))
