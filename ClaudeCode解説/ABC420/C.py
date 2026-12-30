import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
total = sum(map(min, A, B))
for _ in range(Q):
    c, x, v = input().split()
    x = int(x) - 1
    total -= min(A[x], B[x])
    if c == "A":
        A[x] = int(v)
    else:
        B[x] = int(v)
    total += min(A[x], B[x])
    print(total)
