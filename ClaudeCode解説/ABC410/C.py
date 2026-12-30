import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
A = list(range(1, N + 1))
start = 0
out = []
for _ in range(Q):
    q = list(map(int, input().split()))
    if q[0] == 1:
        A[(start + q[1] - 1) % N] = q[2]
    elif q[0] == 2:
        out.append(A[(start + q[1] - 1) % N])
    else:
        start = (start + q[1]) % N
print("\n".join(map(str, out)))
