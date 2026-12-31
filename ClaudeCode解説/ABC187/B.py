N = int(input())
P = [tuple(map(int, input().split())) for _ in range(N)]
ans = 0
for i in range(N):
    x, y = P[i]
    for j in range(i):
        a, b = P[j]
        if abs(y - b) <= abs(x - a):
            ans += 1
print(ans)
