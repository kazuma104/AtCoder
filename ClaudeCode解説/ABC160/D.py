N, X, Y = map(int, input().split())
count = [0] * N
for i in range(1, N):
    to_x = abs(i - X) + 1
    for j in range(i + 1, N + 1):
        count[min(j - i, to_x + abs(j - Y))] += 1
print("\n".join(map(str, count[1:])))
