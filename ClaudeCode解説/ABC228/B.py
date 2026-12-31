N, X = map(int, input().split())
A = list(map(int, input().split()))
known = [False] * (N + 1)
now = X
ans = 0
while not known[now]:
    known[now] = True
    ans += 1
    now = A[now - 1]
print(ans)
