L, R = map(int, input().split())
ans = []
while L < R:
    size = 1
    while L % (2 * size) == 0 and L + 2 * size <= R:
        size *= 2
    ans.append((L, L + size))
    L += size
print(len(ans))
for l, r in ans:
    print(l, r)
