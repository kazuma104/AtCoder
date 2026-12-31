N = int(input())
A = list(map(int, input().split()))
count = [0] * (N + 1)
ans = 1
for i in range(N):
    a = A[i]
    if i > 0 and A[i - 1] != a:
        ans += i - count[a]
    count[a] += 1
print(ans)
