from collections import Counter

N = int(input())
A = list(map(int, input().split()))
total = Counter(A)
left = Counter()
ans = 0
for a in A:
    if a % 5 == 0:
        x, y = a // 5 * 7, a // 5 * 3
        p, q = left[x], left[y]
        ans += p * q + (total[x] - p) * (total[y] - q)
    left[a] += 1
print(ans)
