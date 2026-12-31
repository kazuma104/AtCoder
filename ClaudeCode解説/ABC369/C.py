N = int(input())
A = list(map(int, input().split()))
length = 1
ans = 1
for r in range(1, N):
    if r >= 2 and A[r] - A[r - 1] == A[r - 1] - A[r - 2]:
        length += 1
    else:
        length = 2
    ans += length
print(ans)
