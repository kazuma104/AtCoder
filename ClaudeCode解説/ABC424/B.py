N, M, K = map(int, input().split())
c = [0] * (N + 1)
ans = []
for _ in range(K):
    a, b = map(int, input().split())
    c[a] += 1
    if c[a] == M:
        ans.append(a)
print(*ans)
