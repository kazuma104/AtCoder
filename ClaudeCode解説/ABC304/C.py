def main():
    N, D = map(int, input().split())
    P = [tuple(map(int, input().split())) for _ in range(N)]
    sick = [False] * N
    sick[0] = True
    queue = [0]
    for i in queue:
        x, y = P[i]
        for j in range(N):
            if not sick[j] and (P[j][0] - x) ** 2 + (P[j][1] - y) ** 2 <= D * D:
                sick[j] = True
                queue.append(j)
    for s in sick:
        print("Yes" if s else "No")


main()
