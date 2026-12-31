N, Q = map(int, input().split())
line = list(range(N + 1))
place = list(range(N + 1))
for _ in range(Q):
    x = int(input())
    i = place[x]
    j = i + 1 if i < N else i - 1
    y = line[j]
    line[i], line[j] = y, x
    place[x], place[y] = j, i
print(*line[1:])
