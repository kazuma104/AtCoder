from collections import defaultdict

N = int(input())
A = list(map(int, input().split()))
count = defaultdict(int)
ans = 0
for j, a in enumerate(A):
    ans += count[j - a]
    count[j + a] += 1
print(ans)
