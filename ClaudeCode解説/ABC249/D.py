N = int(input())
A = list(map(int, input().split()))
MAX = max(A)
count = [0] * (MAX + 1)
for a in A:
    count[a] += 1
ans = 0
for x in range(1, MAX + 1):
    if count[x]:
        for y in range(1, MAX // x + 1):
            ans += count[x] * count[y] * count[x * y]
print(ans)
