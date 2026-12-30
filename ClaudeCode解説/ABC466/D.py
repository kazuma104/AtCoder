import sys

data = list(map(int, sys.stdin.buffer.read().split()))
N, M = data[0], data[1]
row = [0] * (N + 1)
column = [0] * (N + 1)
R, C = data[2::2], data[3::2]
for i in range(M):
    row[R[i]] = i
    column[C[i]] = i
print(sum(row[R[i]] == i and column[C[i]] == i for i in range(M)))
