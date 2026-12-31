A, B = map(int, input().split())
ans = 0
for x in range(A, B + 1):
    s = str(x)
    if s == s[::-1]:
        ans += 1
print(ans)
