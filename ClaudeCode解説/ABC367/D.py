N, M = map(int, input().split())
A = list(map(int, input().split()))
L = sum(A)
count = [0] * M
p = 0
ans = 0
for a in A:
    ans += count[p] + count[(p - L) % M]
    count[p] += 1
    p = (p + a) % M
print(ans)
