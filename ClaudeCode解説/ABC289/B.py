N, M = map(int, input().split())
R = set(map(int, input().split())) if M > 0 else set()
ans = []
group = []
for i in range(1, N + 1):
    group.append(i)
    if i not in R:
        ans += group[::-1]
        group = []
print(*ans)
