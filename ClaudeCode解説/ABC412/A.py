ans = 0
for _ in range(int(input())):
    A, B = map(int, input().split())
    if B > A:
        ans += 1
print(ans)
