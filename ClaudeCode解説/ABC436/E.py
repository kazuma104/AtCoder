N = int(input())
P = [int(x) - 1 for x in input().split()]
seen = [False] * N
ans = 0
for i in range(N):
    k = 0
    while not seen[i]:
        seen[i] = True
        i = P[i]
        k += 1
    ans += k * (k - 1) // 2
print(ans)
