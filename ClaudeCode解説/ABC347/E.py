N, Q = map(int, input().split())
X = list(map(int, input().split()))
A = [0] * (N + 1)
start = [-1] * (N + 1)  # 入ったときの、直前の合計（-1 は入っていない）
size = 0
total = 0
for x in X:
    if start[x] >= 0:
        A[x] += total - start[x]
        start[x] = -1
        size -= 1
    else:
        start[x] = total
        size += 1
    total += size
for j in range(1, N + 1):
    if start[j] >= 0:
        A[j] += total - start[j]
print(*A[1:])
