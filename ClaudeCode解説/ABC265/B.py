N, M, T = map(int, input().split())
A = list(map(int, input().split()))
bonus = [0] * (N + 1)
for _ in range(M):
    x, y = map(int, input().split())
    bonus[x] = y
ok = True
for i in range(N - 1):
    T -= A[i]
    if T <= 0:
        ok = False
        break
    T += bonus[i + 2]
print("Yes" if ok else "No")
