def main():
    H, W = map(int, input().split())
    # 周りを 1 で囲んで、1 列に並べる
    grid = "1" * (W + 2)
    for _ in range(H):
        grid += "1" + input() + "1"
    grid += "1" * (W + 2)
    size = len(grid)
    color = [(i // (W + 2) + i % (W + 2)) % 2 for i in range(size)]
    moves = (-1, 1, -W - 2, W + 2)

    def possible(side):  # side の色の「2」を、全部組にできるか
        starts = [i for i in range(size) if grid[i] == "2" and color[i] == side]
        graph = {i: [i + d for d in moves if grid[i + d] != "1"] for i in starts}
        mate = [-1] * size  # 相手のマス
        while True:
            level = [-1] * size
            queue = [i for i in starts if mate[i] < 0]
            if not queue:
                return True
            free = queue[:]
            for i in queue:
                level[i] = 0
            for i in queue:
                for j in graph[i]:
                    k = mate[j]
                    if k >= 0 and level[k] < 0:
                        level[k] = level[i] + 1
                        queue.append(k)
            pointer = dict.fromkeys(queue, 0)
            changed = False
            for s in free:
                path = [s]
                while path:
                    i = path[-1]
                    if pointer[i] == len(graph[i]):
                        path.pop()
                        if path:
                            pointer[path[-1]] += 1
                        continue
                    k = mate[graph[i][pointer[i]]]
                    if k < 0:  # 空いている相手が見つかった
                        for x in path:
                            y = graph[x][pointer[x]]
                            mate[x] = y
                            mate[y] = x
                        changed = True
                        break
                    if level[k] == level[i] + 1:
                        path.append(k)
                    else:
                        pointer[i] += 1
            if not changed:
                return False

    print("Yes" if possible(0) and possible(1) else "No")


main()
