import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
box = list(range(N + 1))
place = list(range(N + 1))
here = list(range(N + 1))
for _ in range(Q):
    q = list(map(int, input().split()))
    if q[0] == 1:
        box[q[1]] = here[q[2]]
    elif q[0] == 2:
        a, b = q[1], q[2]
        x, y = here[a], here[b]
        here[a], here[b] = y, x
        place[x], place[y] = b, a
    else:
        print(place[box[q[1]]])
