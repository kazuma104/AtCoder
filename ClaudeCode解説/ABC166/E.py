from collections import defaultdict

N = int(input())
A = list(map(int, input().split()))
count = defaultdict(int)  # i + A_i の個数
ans = 0
for j, a in enumerate(A, start=1):
    ans += count[j - a]
    count[j + a] += 1
print(ans)
