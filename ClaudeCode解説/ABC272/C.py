N = int(input())
A = sorted(map(int, input().split()), reverse=True)
ans = -1
for r in (0, 1):
    group = [a for a in A if a % 2 == r]
    if len(group) >= 2:
        ans = max(ans, group[0] + group[1])
print(ans)
