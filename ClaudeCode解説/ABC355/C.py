N, T = map(int, input().split())
A = list(map(int, input().split()))
row = [0] * N
col = [0] * N
d1 = d2 = 0
ans = -1
for turn, a in enumerate(A, 1):
    i, j = divmod(a - 1, N)
    row[i] += 1
    col[j] += 1
    d1 += i == j
    d2 += i + j == N - 1
    if N in (row[i], col[j], d1, d2):
        ans = turn
        break
print(ans)
