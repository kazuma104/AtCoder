N = int(input())
A = list(map(int, input().split()))
ans = 0
for l in range(N):
    for r in range(l, N):
        B = A[l:r + 1]
        s = sum(B)
        if all(s % b != 0 for b in B):
            ans += 1
print(ans)
