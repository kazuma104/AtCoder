import sys
input = sys.stdin.readline

N, M, Q = map(int, input().split())
all_ok = [False] * (N + 1)
pages = set()
for _ in range(Q):
    q = tuple(map(int, input().split()))
    if q[0] == 1:
        pages.add(q[1:])
    elif q[0] == 2:
        all_ok[q[1]] = True
    else:
        print("Yes" if all_ok[q[1]] or q[1:] in pages else "No")
