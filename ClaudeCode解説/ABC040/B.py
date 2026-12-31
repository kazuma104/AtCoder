n = int(input())
ans = n
for a in range(1, n + 1):
    for b in range(a, n // a + 1):
        ans = min(ans, (b - a) + (n - a * b))
print(ans)
