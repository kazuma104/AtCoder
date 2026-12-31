N = int(input())
pos = {}
ans = 0
for _ in range(N):
    a, s = input().split()
    a = int(a)
    if s in pos:
        ans += abs(a - pos[s])
    pos[s] = a
print(ans)
