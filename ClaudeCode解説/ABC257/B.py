N, K, Q = map(int, input().split())
A = list(map(int, input().split())) + [N + 1]
for l in map(int, input().split()):
    if A[l - 1] + 1 != A[l]:
        A[l - 1] += 1
print(*A[:K])
