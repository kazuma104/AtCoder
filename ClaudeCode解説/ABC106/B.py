N = int(input())
ans = 0
for x in range(1, N + 1, 2):
    if sum(x % d == 0 for d in range(1, x + 1)) == 8:
        ans += 1
print(ans)
