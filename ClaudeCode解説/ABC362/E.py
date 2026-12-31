N = int(input())
A = list(map(int, input().split()))
MOD = 998244353
ans = [0] * (N + 1)
ans[1] = N
count = [{} for _ in range(N)]  # count[j][d][k]
for j in range(N):
    for i in range(j):
        d = A[j] - A[i]
        now = count[j].setdefault(d, [0] * (N + 1))
        now[2] += 1
        if d in count[i]:
            before = count[i][d]
            for k in range(2, N):
                now[k + 1] += before[k]
    for lengths in count[j].values():
        for k in range(2, N + 1):
            ans[k] += lengths[k]
print(*[x % MOD for x in ans[1:]])
