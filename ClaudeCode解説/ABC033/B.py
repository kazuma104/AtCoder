N = int(input())
towns = [input().split() for _ in range(N)]
total = sum(int(p) for s, p in towns)
ans = "atcoder"
for s, p in towns:
    if int(p) * 2 > total:
        ans = s
print(ans)
