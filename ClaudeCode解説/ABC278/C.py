import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
follow = set()
for _ in range(Q):
    t, a, b = map(int, input().split())
    if t == 1:
        follow.add((a, b))
    elif t == 2:
        follow.discard((a, b))
    else:
        print("Yes" if (a, b) in follow and (b, a) in follow else "No")
