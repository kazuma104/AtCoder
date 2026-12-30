def main():
    N, M = map(int, input().split())
    count = [[0] * N for _ in range(N)]  # 行 i に残っている数 x の個数
    for i in range(N):
        for x in map(int, input().split()):
            count[i][x - 1] += 1
    B = [[] for _ in range(N)]
    for _ in range(M):
        owner = [-1] * N  # 数 x を使っている行

        def search(i, seen):
            for x in range(N):
                if count[i][x] and not seen[x]:
                    seen[x] = True
                    if owner[x] < 0 or search(owner[x], seen):
                        owner[x] = i
                        return True
            return False

        for i in range(N):
            search(i, [False] * N)
        for x in range(N):
            B[owner[x]].append(x + 1)
            count[owner[x]][x] -= 1
    print("Yes")
    for row in B:
        print(*row)


main()
