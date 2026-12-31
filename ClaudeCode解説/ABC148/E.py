N = int(input())
ans = 0
if N % 2 == 0:
    M = N // 2
    while M > 0:
        M //= 5
        ans += M
print(ans)
