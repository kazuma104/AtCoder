N = int(input())
black = {tuple(map(int, input().split())) for _ in range(N)}
ans = 0
while black:
    ans += 1
    stack = [black.pop()]
    while stack:
        i, j = stack.pop()
        for di, dj in ((-1, -1), (-1, 0), (0, -1), (0, 1), (1, 0), (1, 1)):
            to = (i + di, j + dj)
            if to in black:
                black.remove(to)
                stack.append(to)
print(ans)
