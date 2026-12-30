from itertools import accumulate

N, M, K = map(int, input().split())
X, Y = map(int, input().split())
A = [0] + list(accumulate(sorted(map(int, input().split()))))
B = sorted(map(int, input().split()))
money = X + K * Y
i = N  # 買えるデザートの個数
ans = 0
for j in range(M + 1):
    if j > 0:
        money -= B[j - 1]
        Y -= (B[j - 1] + K - 1) // K
    if money < 0 or Y < 0:
        break
    while A[i] > money:
        i -= 1
    ans = max(ans, i + j)
print(ans)
