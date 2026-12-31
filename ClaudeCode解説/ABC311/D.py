def main():
    N, M = map(int, input().split())
    S = [input() for _ in range(N)]
    touched = {(1, 1)}
    stopped = {(1, 1)}
    queue = [(1, 1)]
    for i, j in queue:
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            x, y = i, j
            while S[x + di][y + dj] == ".":
                x += di
                y += dj
                touched.add((x, y))
            if (x, y) not in stopped:
                stopped.add((x, y))
                queue.append((x, y))
    print(len(touched))


main()
