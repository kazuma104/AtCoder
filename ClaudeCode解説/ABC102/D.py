from itertools import accumulate

N = int(input())
A = list(map(int, input().split()))
total = [0] + list(accumulate(A))


def gap(l, m, r):
    # 区間 [l, m) と [m, r) の合計の差
    return abs((total[m] - total[l]) - (total[r] - total[m]))


best = float("inf")
i, k = 1, 3
for j in range(2, N - 1):  # 真ん中の切れ目
    while i + 1 < j and gap(0, i + 1, j) <= gap(0, i, j):
        i += 1
    k = max(k, j + 1)
    while k + 1 < N and gap(j, k + 1, N) <= gap(j, k, N):
        k += 1
    parts = (total[i], total[j] - total[i], total[k] - total[j], total[N] - total[k])
    best = min(best, max(parts) - min(parts))
print(best)
