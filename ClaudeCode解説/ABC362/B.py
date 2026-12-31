P = [tuple(map(int, input().split())) for _ in range(3)]
d = sorted((P[i][0] - P[j][0]) ** 2 + (P[i][1] - P[j][1]) ** 2
           for i, j in [(0, 1), (0, 2), (1, 2)])
print("Yes" if d[0] + d[1] == d[2] else "No")
