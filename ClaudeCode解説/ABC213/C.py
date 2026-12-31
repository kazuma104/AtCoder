import sys
input = sys.stdin.readline

H, W, N = map(int, input().split())
A, B = [], []
for _ in range(N):
    a, b = map(int, input().split())
    A.append(a)
    B.append(b)
row = {a: i for i, a in enumerate(sorted(set(A)), 1)}
col = {b: i for i, b in enumerate(sorted(set(B)), 1)}
for a, b in zip(A, B):
    print(row[a], col[b])
