N, M = map(int, input().split())
students = [tuple(map(int, input().split())) for _ in range(N)]
points = [tuple(map(int, input().split())) for _ in range(M)]
for a, b in students:
    print(min((abs(a - c) + abs(b - d), j + 1) for j, (c, d) in enumerate(points))[1])
