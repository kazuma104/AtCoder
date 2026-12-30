import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
history = [(i, 0) for i in range(N, 0, -1)]
move = {"R": (1, 0), "L": (-1, 0), "U": (0, 1), "D": (0, -1)}
for _ in range(Q):
    t, a = input().split()
    if t == "1":
        x, y = history[-1]
        dx, dy = move[a]
        history.append((x + dx, y + dy))
    else:
        print(*history[-int(a)])
