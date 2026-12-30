N = int(input())
count = [0] * (N + 1)
ans = []
for a in map(int, input().split()):
    count[a] += 1
    if count[a] == 2:
        ans.append(a)
print(*ans)
