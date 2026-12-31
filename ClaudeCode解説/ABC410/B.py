N, Q = map(int, input().split())
c = [0] * N
ans = []
for x in map(int, input().split()):
    if x == 0:
        x = c.index(min(c)) + 1
    c[x - 1] += 1
    ans.append(x)
print(*ans)
