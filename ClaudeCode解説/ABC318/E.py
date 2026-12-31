N = int(input())
A = list(map(int, input().split()))
count = [0] * (N + 1)
total = [0] * (N + 1)
ans = 0
for i, a in enumerate(A):
    q = i - count[a]
    ans += q * count[a] - total[a]
    count[a] += 1
    total[a] += q
print(ans)
