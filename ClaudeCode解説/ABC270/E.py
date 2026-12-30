N, K = map(int, input().split())
A = list(map(int, input().split()))
low, high = 0, 10**12 + 1  # low 周はできる、high 周はできない（か、全部なくなる）
while high - low > 1:
    t = (low + high) // 2
    if sum(min(a, t) for a in A) <= K:
        low = t
    else:
        high = t
rest = K - sum(min(a, low) for a in A)
A = [a - min(a, low) for a in A]
for i in range(N):
    if rest > 0 and A[i] > 0:
        A[i] -= 1
        rest -= 1
print(*A)
