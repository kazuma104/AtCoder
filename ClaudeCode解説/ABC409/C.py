N, L = map(int, input().split())
count = [0] * L
x = 0
count[0] = 1
for d in map(int, input().split()):
    x = (x + d) % L
    count[x] += 1
ans = 0
if L % 3 == 0:
    t = L // 3
    for x in range(t):
        ans += count[x] * count[x + t] * count[x + 2 * t]
print(ans)
