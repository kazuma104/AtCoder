N, W = map(int, input().split())
A = [0, 0] + list(map(int, input().split()))
good = [False] * (3 * 10**6 + 1)
n = N + 2
for i in range(n):
    for j in range(i):
        s = A[i] + A[j]
        for k in range(j):
            good[s + A[k]] = True
print(sum(good[1:W + 1]))
