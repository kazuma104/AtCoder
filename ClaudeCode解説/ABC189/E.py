import sys
input = sys.stdin.readline

N = int(input())
P = [tuple(map(int, input().split())) for _ in range(N)]

X = (1, 0, 0)  # 新しい x = 1*x + 0*y + 0
Y = (0, 1, 0)
history = [(X, Y)]


def minus(v):
    return (-v[0], -v[1], -v[2])


for _ in range(int(input())):
    op = list(map(int, input().split()))
    if op[0] == 1:
        X, Y = Y, minus(X)
    elif op[0] == 2:
        X, Y = minus(Y), X
    elif op[0] == 3:
        X = (-X[0], -X[1], 2 * op[1] - X[2])
    else:
        Y = (-Y[0], -Y[1], 2 * op[1] - Y[2])
    history.append((X, Y))

for _ in range(int(input())):
    a, b = map(int, input().split())
    X, Y = history[a]
    x, y = P[b - 1]
    print(X[0] * x + X[1] * y + X[2], Y[0] * x + Y[1] * y + Y[2])
