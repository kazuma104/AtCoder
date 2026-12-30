N = int(input())
ans = [int(x) - 1 for x in input().split()]
for i in range(N - 1, -1, -1):
    if ans[i] != i:
        ans[i] = ans[ans[i]]
print(*[x + 1 for x in ans])
